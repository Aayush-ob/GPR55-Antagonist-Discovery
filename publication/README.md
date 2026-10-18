# GPR55 final manuscript package

Start with [the Word manuscript](GPR55_Manuscript_Final.docx) or [the linked Markdown manuscript](GPR55_Manuscript_Final.md). The [figure index](Figure_Index.md) maps every figure number to its exact file, caption, panel identity and primary source. Keep this folder structure intact so relative Markdown links continue to work.

Read the [submission checklist](Submission_Checklist.md) before uploading. Final author review, current journal portal rules and stated scientific provenance limitations remain. The package has not been submitted and is not certified submission-ready.

The sole author is Ayush Kumar Dewangan. The acknowledgement states only where the project was performed. No supervisor is named.

Figures 4–11 are plotted from retained numerical outputs; Figures 12–14 were regenerated from matching reduced trajectories. Figure 14 now uses the actual MD temperature of 303.15 K. Original molecular renders are assembled with corrected labels for Figures 1, 2 and 15–17. Every figure has PNG, TIFF and SVG assets. Vector labels do not turn underlying molecular raster renderings into vector images.

Reanalysis input trajectories remain in the parent submission folder, avoiding duplicate large downloads. Reproducibility scripts retain the original absolute ROOT and data locations; change these constants to relocate the workflow. Historical original simulation input files remain on G: and have not been modified. The package's supporting folder contains numerical metrics, checksums, metadata and the retained per-system summaries. No MD simulation was rerun.

The canonical content model is final_content_model.json in the build work folder. build_final_figures.py creates assets and the figure manifest; build_final_package.py builds Markdown and eight editable Word documents from the same names and content. The original audited V2 remains unchanged.

[All files](File_Index.md) · [Verification notes](supporting/FINAL_VERIFICATION_NOTES.md) · [Rebuild command](reproducibility/BUILD_FINAL_PACKAGE.ps1)

## Word navigation and layout

In Microsoft Word, Ctrl+click an in-text citation number to jump to its numbered bibliography entry. Ctrl+click a figure or table mention to jump to the corresponding item. Use Alt+Left to return to your previous location.

Scientific formulas use native editable Word equations with structured subscripts, fractions and radicals. MM/GBSA table variable labels use subscript formatting.

All eight Word documents use A4 portrait pages throughout, with 20 mm margins. All thirteen editable tables fit the 170 mm text area. All seventeen main figure captions appear in numerical order near the relevant sections; figure images are supplied separately. The caption companion matches the main manuscript; keep it beside the main manuscript for its relative document links. Supplementary targets are in Supplementary_Information.docx. The linked Markdown version uses the same numbers, captions, figures and bibliography.

Correspondence email: ayushd9275@gmail.com. The acknowledgement is institution-only. This formatting revision adds no scientific analyses or downloads and preserves the audited results and limitations. Author review and the remaining scientific provenance checks in the submission checklist still apply.

Read [the proofreading report](Proofreading_Report.md) for the editorial changes and remaining scientific issues.

Read [the journal selection and submission guide](Journal_Submission_Guide.md) for verified publisher requirements, file upload mapping, submission steps and outstanding journal-specific checks.

The latest formatting scripts are format_linked_manuscript.py followed by make_a4_portrait.py and revise_disclosure_and_figures.py, followed by format_native_equations.py and proofread_package.py, then validate_linked_revision.py and validate_a4_layout.py in reproducibility. The A4 conversion must run after the earlier document builder. They use the retained reference DOCX and saved task workspace; earlier scientific build scripts describe the preceding analysis workflow. TABLE_NUMBERING_MAP.json and REFERENCE_NUMBERING_MAP.json record changes from the previous package numbers. Historical audit reports retain their original numbering.

## Public project repository

https://github.com/Aayush-ob/GPR55-Antagonist-Discovery

This edition removes forced table page breaks and repeats column headers on continued tables. It retains the thesis-derived scientific findings and limitations. The thesis document and full raw trajectories are excluded from the public deposit.
