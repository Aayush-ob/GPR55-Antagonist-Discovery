# Reproducing and checking the corrected analysis

## Validate the deposited results

Python 3.10 or later is sufficient for the repository checks; no scientific packages or raw trajectories are needed.

```sh
python scripts/validate_repository.py
```

The validator checks twelve per-frame datasets and summaries, 14,012 saved frames, numerical summary agreement, six initially separated systems, Word citation/table/figure targets, table header repetition, A4 portrait sections, exclusion of the thesis and raw trajectories, and local Markdown links.

## Recompute from original trajectories

`scripts/recalculate_interactions.py` preserves the retained corrected interaction algorithm, with portable input and output arguments replacing the original author's absolute paths. It has been syntax-checked and its command-line help checked; the trajectories have not been rerun for this repository organisation. Recorded software versions are in `scripts/recorded_analysis_versions.txt`; the public entry point accepts local input/output paths.

Install scientific dependencies in a separate environment:

```sh
python -m venv .venv
python -m pip install -r requirements-analysis.txt
python scripts/recalculate_interactions.py --help
python scripts/recalculate_interactions.py --input-root /path/to/inputs --output /path/to/recomputed AM251_P0
```

On Windows activate `.venv\Scripts\Activate.ps1`; on Linux/macOS activate `.venv/bin/activate` before the pip command. The input directory must contain `analysis_inputs/<system>/COM.prmtop`, `complex_ref.pdb` and `complex.xtc`, and `ligand_inputs/<ligand>.sdf`. System names match `data/derived/`. Without explicit names, all directories in `analysis_inputs/` are selected. Existing completed summaries are skipped unless `--recompute` is supplied. The script does not download inputs.

Full production topologies and trajectories remain available from the author on reasonable request. The thesis, raw trajectories, software runtime bundles and cloud credentials are excluded. A complete authenticated production-input ledger is not deposited.

## Figures and source data

Use [the figure index](../publication/Figure_Index.md) to match numbered captions to PNG, TIFF and SVG files. The main manuscript contains captions and native tables; images are separate.

`data/derived/` contains the twelve per-frame datasets and system summaries. `data/protein_descriptors/` retains the original GROMACS traces. `data/ligands/` contains retained SDF structures. `data/pca_dccm/` contains the saved arrays and analysis definitions. `data/evidence/` contains MM/GBSA components, chemistry checks and production/provenance evidence. These records support inspection and do not remove the scientific limitations.

`PUBLICATION_FILES.sha256` records the current publication files. `MANIFEST.json` inventories current repository files. Tables 1–13 and Figures 1–17 are the current numbering, plus supplementary Figure S1. Superseded archives and task-local document builders are removed from the current branch; Git history is preserved.
