from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1];OUT=BASE/'outputs/GPR55_Publication_Package_Proofread'
p=BASE/'work/reference_metadata_proofread.json';records=json.loads(p.read_text(encoding='utf8'))
r=next(x for x in records if x['number']==19)
r.update(status='publisher metadata verified',publisher_url='https://www.nature.com/articles/srep42717',title=['SwissADME: a free web tool to evaluate pharmacokinetics, drug-likeness and medicinal chemistry friendliness of small molecules'],authors=[{'given':'Antoine','family':'Daina'},{'given':'Olivier','family':'Michielin'},{'given':'Vincent','family':'Zoete'}],journal=['Scientific Reports'],volume='7',article_number='42717',verification_date='2026-10-18');r.pop('error',None)
p.write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8');(OUT/'supporting/REFERENCE_METADATA_PROOFREAD.json').write_text(p.read_text(encoding='utf8'),encoding='utf8')
report='''# GPR55 publication package proofreading report

Completed 18 October 2026. Use [the proofread manuscript](GPR55_Manuscript_Final.docx) and its matching files in this package as the current working version.

## Scope and outcome

The full manuscript, abstract, 13 main tables, 17 main figure captions, 46 references, supplementary information, cover letter, title page, declarations, highlights, checklist and navigation files were read for proofreading. All 18 scientific figure previews and the graphical abstract were inspected for their visible titles, compound identifiers, panels and units. The journal guide was checked for consistency with this package; its earlier source-check dates and outstanding journal-specific verification items remain explicit.

Grammar, wording, spelling, punctuation, abbreviation definitions and table headings were corrected. British spelling is used consistently in the manuscript and its title. Published article titles and official CRediT role names retain their source wording. The source audited manuscript remains unchanged.

## Main corrections

- Restricted endpoint-comparison wording to the selected simulation cohort. The study does not report endpoint estimates for every compound in the screening library.
- Removed the unexplained asterisk after 0.532 in Table 7; the probability itself is unchanged. Clarified that the 0.60 exclusion threshold concerns Ames and hERG predictions, rather than DILI predictions.
- Defined key abbreviations, including MD, MM/GBSA, ADMET, RMSD, RMSF, SASA, PCA, DCCM, HOMO and LUMO. Expanded physicochemical and supplementary-table headings.
- Explained the displacement averages in the correlation equation and the occupancy ratio used for the projected-energy maps. The retained plotting code supports those definitions.
- Defined H and L in the DFT table note, standardised minus signs and reference page-range typography, and corrected bibliographic spacing and initials.
- Matched manuscript terminology across captions, the cover letter, highlights and companion documents. The AI disclosure names only ChatGPT (OpenAI) and Claude (Anthropic); the acknowledgement remains institution-only.
- Changed Figure 14’s title to “Principal component sampling and projected energy.” Added kcal/mol to the graphical abstract’s MM/GBSA heading and matched its spelling to the manuscript. These are vector-label edits and exports; no simulation, correlation, PCA or binding-energy calculation was rerun.

## Reference checks

All 44 DOI-bearing references were checked at the bibliographic level: 43 against publisher-deposited [Crossref metadata](https://api.crossref.org/) and the SwissADME reference against its [publisher page](https://www.nature.com/articles/srep42717). The saved metadata and source URLs are in [the reference-check record](supporting/REFERENCE_METADATA_PROOFREAD.json). The two remaining entries are software website citations, with their previously recorded access dates retained.

This verifies bibliographic correspondence, not that every cited full-text article supports every scientific statement. Citation numbers and their targets remain unchanged.

## Preservation and layout checks

The main manuscript retains 13 editable tables, 17 numbered figure captions, 46 bibliography targets and 112 internal citation/figure/table links. It contains no embedded images. All 12 native manuscript equations and the caption companion’s equation are preserved exactly as editable Word mathematics. Numerical table entries are unchanged apart from an unexplained footnote marker and typographic minus signs. A4 portrait pages and 20 mm margins are retained throughout.

[The edit log](supporting/PROOFREADING_CHANGE_LOG.json) records before/after paragraph text. [Preservation checks](supporting/PROOFREADING_INVARIANTS.json), [layout checks](supporting/A4_PORTRAIT_QA.json) and [render review](supporting/DOCUMENT_RENDERING_QA.json) record the final validation.

## Issues that proofreading cannot resolve

The manuscript still discloses six initially separated systems, the need to review 4 fs runs and ligand hydrogen masses, incomplete production force-field provenance, unequal physical MM/GBSA sampling windows, incomplete cached-docking provenance, and the absent experimental-reference redocking benchmark. Different DFT basis sets and incomplete orbital/surface rendering provenance also limit comparisons. Dense residue labels in the original molecular renderings, particularly Figures 2 and 15, need checking at the journal’s final print size.

The current JMGM author guide, exact upload requirements and charges still require direct verification. No submission or payment has been made. This proofread package is ready for author review; proofreading does not establish scientific submission readiness. See [the submission checklist](Submission_Checklist.md) and [journal guide](Journal_Submission_Guide.md).
'''
(OUT/'Proofreading_Report.md').write_text(report,encoding='utf8')
