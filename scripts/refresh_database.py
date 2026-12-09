"""Refresh the site's pathway data and downloads from one curation workbook."""

import argparse
from collections import Counter
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

from convert_to_json import INPUT_FILE, OUTPUT_FILE, ROOT_DIR, build_database
from export_tables import CSV_PATH, XLSX_PATH, collect_rows, write_csv, write_xlsx


def refresh(workbook):
    data = ROOT_DIR / "data"
    downloads = ROOT_DIR / "public/downloads"
    # Serialize refreshes so the five outputs always come from one workbook.
    lock = data / ".refresh-in-progress"
    lock.mkdir()
    try:
        with TemporaryDirectory(prefix=".refresh-", dir=data) as temp:
            stage = Path(temp)
            # Both existing readers must see the same saved revision.
            source = stage / "source.xlsx"
            shutil.copyfile(workbook, source)
            db = build_database(source, stage / "pathways.json")
            rows = collect_rows(source)
            counts = Counter(r[0] for r in rows if r[4] or r[8] or r[9])
            expected = {key: len(p["steps"]) for key, p in db["pathways"].items()}
            if counts != Counter(expected):
                raise ValueError("JSON and table step counts differ by MIBiG entry")

            write_csv(rows, stage / "pathways.csv")
            write_xlsx(rows, stage / "pathways.xlsx")
            shutil.copyfile(stage / "pathways.json", stage / "download.json")
            shutil.copyfile(stage / "pathways.csv", stage / "download.csv")
            outputs = {
                stage / "pathways.xlsx": Path(XLSX_PATH),
                stage / "pathways.csv": Path(CSV_PATH),
                stage / "pathways.json": OUTPUT_FILE,
                stage / "download.csv": downloads / "T1PKS_NRPS_pathways_v1.csv",
                stage / "download.json": downloads / "biosynthesis_pathways_v1.json",
            }
            # A locked destination (e.g. Excel) must not leave a partial refresh.
            backups = {}
            replaced = []
            for src, dest in outputs.items():
                dest.parent.mkdir(parents=True, exist_ok=True)
                if dest.exists():
                    backup = stage / (src.name + ".bak")
                    shutil.copyfile(dest, backup)
                    backups[dest] = backup
            try:
                for src, dest in outputs.items():
                    src.replace(dest)
                    replaced.append(dest)
            except OSError:
                for dest in reversed(replaced):
                    if dest in backups:
                        backups[dest].replace(dest)
                    else:
                        dest.unlink()
                raise
    finally:
        lock.rmdir()
    print(f"Refreshed site data and downloads from {workbook.name}: "
          f"{len(expected)} BGCs, {sum(expected.values())} steps.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path, nargs="?", default=INPUT_FILE)
    args = parser.parse_args()
    try:
        refresh(args.workbook)
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
