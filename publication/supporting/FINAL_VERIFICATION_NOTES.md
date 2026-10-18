# Final publication package verification notes

The original audited V2 manuscript remains unchanged. The final manuscript preserves the reported MM/GBSA values and their interpretation. The institution-only acknowledgement is the wording approved in this conversation.

## Reference checks

Forty-one original DOI records were retrieved from Crossref; their publisher-supplied metadata are retained in reference_verification.json. Metadata retrieval establishes bibliographic identity, not full-text scientific verification. Xia et al. was additionally checked at the primary publisher page https://www.nature.com/articles/s41422-024-01044-w and RCSB https://www.rcsb.org/structure/8ZX5 . The paper appears in the 2025 volume despite online publication in 2024. Issue years were preferred over online-first dates where print metadata were available.

The source's Becke reference described a different hybrid-functional paper. It was replaced for the B3LYP method citation with Becke, Density-functional thermochemistry III, J Chem Phys 98 (1993) 5648–5652, DOI 10.1063/1.464913. Primary confirmation: https://pubs.aip.org/aip/jcp/article-abstract/98/7/5648/842114/Density-functional-thermochemistry-III-The-role-of . The old citation remains in the source copy, original Crossref metadata and before/after diff.

Two references were added for methods actually used or discovered: MDTraj, DOI 10.1016/j.bpj.2015.08.015 (primary article https://www.sciencedirect.com/science/article/pii/S0006349515008267), and def2 basis sets, DOI 10.1039/B508541A (primary RSC page https://pubs.rsc.org/en/content/articlelanding/2005/cp/b508541a). RDKit and PyMOL software pages were checked at https://www.rdkit.org/ and https://pymol.org/ . The final reference list contains 46 cited entries. Access date: 17 October 2026.

## Figure and numerical checks

Figure titles and filenames are defined once in figure_manifest.json. The same identifiers are used in the Markdown manuscript, Figure_Index.md and Word bookmarks. Figures 4–8 preserve original protein descriptor values and read time units from each XVG header; ps values are converted to ns, whereas ns values are retained. RMSF rows are mapped to GPR55 residues 15–294 using reference-PDB residue order. Every time trace covers approximately 0–100 ns.

Figures 9–11 and S1 use the corrected matched-atom per-frame outputs and explicit interaction definitions. Figure 12 uses matched trajectory coordinates with receptor alignment. Figures 13–14 use recomputed GPR55 Cα correlations and separate-system PCA. PCA uses the top two singular triplets with ARPACK tolerance 1e-10 and fixed seed; a normalized projection residual below 1e-7 is required. Empty histogram bins are masked and the temperature is 303.15 K. Matrix arrays and settings are supplied.

Main scientific limitations remain explicit in the manuscript and submission checklist. Correcting an analysis does not validate an initially separated ligand pose, certify ligand integration under a 4 fs timestep, authenticate every cached docking job or equalize MM/GBSA physical sampling windows. The document package is prepared for author review and is not certified submission-ready.

## Document rendering

The bundled LibreOffice converter is unavailable on this Windows runtime. Eight documents were exported through a newly created hidden Microsoft Word COM instance, then the packaged render_docx.py rasterization workflow was used with the Word PDF converter adapter. Page images and intermediate PDFs are internal QA artifacts, retained in the parent _build_work folder rather than delivered as manuscript substitutes.

## Linked Word formatting revision

The final main manuscript contains figure captions in sequence, with images supplied as separate files. Citation numbers, figure mentions and table mentions link to explicit Word bookmarks. All 112 main internal links have matching targets and exactly cover the source mentions. Caption companion links resolve to the main or supplementary document. Numbered Word SEQ fields define main table and figure captions. Reference and table numbers were reordered for their first appearance in the interleaved manuscript; the maps are retained. The supplied example documents remain unchanged. No new scientific calculations or data downloads were performed in this revision.
