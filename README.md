# NPdia: NRPS/PKS biosynthesis pathway encyclopedia

> Domain-resolved, step-by-step chemical structures for Type I PKS and NRPS biosynthetic pathways

## About

NPdia (NRPS/PKS biosynthesis pathway encyclopedia) is a manually curated database of Type I PKS (T1PKS) and NRPS biosynthetic pathways from Actinomycetota, providing step-by-step SMILES representations (a plain-text notation for chemical structures) of every biosynthetic intermediate from starter unit loading to final scaffold release.

Actinomycetota contribute 51% of all bacterial BGCs, and T1PKS and NRPS represent 42% of Actinomycetota BGCs — yet the biochemical intermediates they produce have never been systematically represented. NPdia fills this gap by linking each enzymatic domain to its chemical outcome, making genotype–phenotype relationships explicit at domain resolution.

All entries are curated from primary literature and validated using an AI-assisted pipeline integrated with BGC GenBank files. The full dataset — step-by-step SMILES, tabular reaction data, and source GenBank files — is freely downloadable for use in pathway engineering, machine learning, and drug discovery.

## Key Features

- **Step-by-step SMILES** for every biosynthetic intermediate
- **Gene-to-reaction mapping** with domain-level annotation (including inactive, missing, transAT, and iterative states)
- **Search and filter** by class, organism, or compound
- **Full dataset download** for downstream analysis and reuse (e.g., machine-learning training, retrobiosynthetic prediction)

## Refresh the pathway database

From the project root, run `py scripts/refresh_database.py` on Windows, or
`python3 scripts/refresh_database.py` on Linux/macOS. The script uses Python
with `openpyxl` and defaults to the 261209 curation workbook in `data/raw`.
Pass a quoted workbook path as the final argument to use a later revision.

The command rebuilds the normalized pathway JSON, the processed CSV and XLSX,
and the CSV and JSON served by the Download page. It applies the existing
publication exclusions and checks step counts per entry before replacing files.
Species, gene loci, MIBiG links, and the supplemental GenBank ZIP have separate
sources. Rebuild the site to update pre-rendered pages.
