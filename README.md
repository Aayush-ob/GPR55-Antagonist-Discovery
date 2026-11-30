# GPR55 computational screening and molecular dynamics

Research files accompanying **Structure-Based Virtual Screening and Molecular Dynamics Reprioritisation of Candidate GPR55 Ligands at Three Receptor Sites**, by Ayush Kumar Dewangan.

This manuscript is derived from the author's thesis and existing project data. The publication package revises the writing, corrects selected analyses and reports limitations explicitly. No new molecular dynamics simulations were run for that revision. **The thesis document is not included.**

## Start here

| Content | Location |
|---|---|
| Current manuscript | [Word](publication/GPR55_Manuscript_Final.docx) · [linked Markdown](publication/GPR55_Manuscript_Final.md) |
| Figure numbering and captions | [Figure index](publication/Figure_Index.md) · [caption document](publication/Figure_Captions.docx) |
| Supplementary information | [Word](publication/Supplementary_Information.docx) · [Markdown](publication/Supplementary_Information.md) |
| Corrected per-frame data | [Twelve systems](data/derived/) |
| Reproduction instructions | [Reproducibility guide](docs/REPRODUCIBILITY.md) |
| Interpretation and limitations | [Scientific status](docs/SCIENTIFIC_STATUS.md) |

The repository is a research record accompanying an unpublished manuscript. It does not demonstrate ligand binding, GPR55 antagonism or anticancer efficacy. The existing repository name is retained for continuity. Superseded drafts, duplicate outputs, reviewer correspondence and the historical archive are absent from the current files; older commits remain recoverable in Git history.

## Main findings

| Region | Endpoint MM/GBSA comparison in kcal/mol | Interpretation |
|---|---|---|
| P0 orthosteric | AM251 −35.06 ± 4.33; compound 11569386 −26.30 ± 1.94 | AM251 is more favourable by 8.76 under this model. |
| P3 proposed extracellular region | Compound 2961621 −7.42 ± 2.42; AM251 −6.72 ± 2.40 | The 0.70 difference does not establish superiority. |
| PPI intracellular interface | AM251 −13.03 ± 2.14; CHEMBL432162 −3.79 ± 4.94 | Selected interface candidates are not favoured over the reference placement. |

Values are endpoint estimates, with reported frame-level standard deviations. Twelve retained systems cover 100 ns each. Corrected analysis identifies six systems without an initial protein–ligand heavy-atom contact below 0.6 nm. That preparation issue limits intended-site comparisons.

The structure used is AM251-bound **PDB 8ZX5**, with engineered miniGα13. The deposited resolution is 3.03 Å; the primary publication describes the AM251 reconstruction at 3.19 Å. AM251 is a structural reference and is reported to activate GPR55 in the cited structural study's tested conditions. The manuscript avoids calling it a demonstrated antagonist in these simulations.

## Repository layout

```text
publication/                current manuscript, figures and supplementary information
data/derived/               corrected per-frame CSVs and system summaries
data/evidence/              energy, production, chemistry and validation evidence
simulation_settings/        GROMACS .mdp files used for all twelve systems
scripts/                    portable analysis entry point and repository validation
docs/                       methods, scientific status and data dictionary
.github/workflows/          automatic repository validation
```

Run `python scripts/validate_repository.py` to check the public data, Word targets and repository links. Full trajectory recomputation requires the original inputs, which are not bundled. See the reproducibility guide before attempting it.

## Access and citation

Use the GitHub **Code → Download ZIP** button or clone this repository. Open the Word documents in Microsoft Word; Ctrl+click a citation or figure/table mention to follow its link, and Alt+Left to return. Keep companion documents in their supplied relative locations.

Use [CITATION.cff](CITATION.cff) for repository attribution. This repository is archived on Zenodo; the DOI for all versions is [10.5281/zenodo.24683238](https://doi.org/10.5281/zenodo.24683238). There is no journal acceptance or peer-reviewed validation implied by this deposit. Code in `scripts/` is under the [MIT licence](LICENSE); the manuscript, figures and data are under [CC BY 4.0](LICENSE-CONTENT.md). No new third-party rights are asserted.

Contact: Ayush Kumar Dewangan, ayushd9275@gmail.com.
