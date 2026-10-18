# Reproducing and checking the corrected analysis

## Validate the deposited results

Python 3.10 or later is sufficient for the repository checks; no scientific packages or raw trajectories are needed.

```sh
python scripts/validate_repository.py
```

The validator checks twelve per-frame datasets and summaries, 14,012 saved frames, numerical summary agreement, six initially separated systems, Word citation/table/figure targets, table header repetition, A4 portrait sections, exclusion of the thesis and raw trajectories, and local Markdown links outside the historical archive.

## Recompute from original trajectories

`scripts/recalculate_interactions.py` preserves the retained corrected interaction algorithm, with portable input and output arguments replacing the original author's absolute paths. It has been syntax-checked and its command-line help checked; the trajectories have not been rerun for this repository organisation. The original executed script is retained in `publication/reproducibility/` as provenance, along with the recorded software versions.

Install scientific dependencies in a separate environment:

```sh
python -m venv .venv
python -m pip install -r requirements-analysis.txt
python scripts/recalculate_interactions.py --help
python scripts/recalculate_interactions.py --input-root /path/to/inputs --output /path/to/recomputed AM251_P0
```

On Windows activate `.venv\Scripts\Activate.ps1`; on Linux/macOS activate `.venv/bin/activate` before the pip command. The input directory must contain `analysis_inputs/<system>/COM.prmtop`, `complex_ref.pdb` and `complex.xtc`, and `ligand_inputs/<ligand>.sdf`. System names match `data/derived/`. Without explicit names, all directories in `analysis_inputs/` are selected. Existing completed summaries are skipped unless `--recompute` is supplied. The script does not download inputs.

Full production topologies and trajectories remain available from the author on reasonable request. The thesis, raw trajectories, software runtime bundles and cloud credentials are excluded. The archive contains historical configuration files, but it is not a complete authenticated production-input ledger.

## Figures and document provenance

Use `publication/Figure_Index.md` to match each numbered caption with its PNG, TIFF and SVG. The main Word manuscript contains captions and native tables, with images supplied separately. `publication/supporting/` retains scientific evidence and audit records. `publication/reproducibility/` retains the original task-local build scripts: many require the author's original workspace and are provenance records, not one-command portable document builders. Do not run them expecting to download a complete project or reconstruct absent production inputs.

`PUBLICATION_FILES.sha256` records the deposited publication files. `MANIFEST.json` inventories the current repository files. Historical numbering maps are retained; the current paper has Tables 1–13 and Figures 1–17, plus supplementary Figure S1.
