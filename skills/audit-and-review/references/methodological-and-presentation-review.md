# Methodological Review Of Research/Analysis And Presentation/Usability QA

Examine whether research and analytical outputs justify their conclusions, and inspect document usability, accessibility, and rendered presentation—strictly separating observable defects from unobservable internal steps and preserving intentional author style.

## Methodological Audit Of Research And Analyses

Evaluate whether the visible investigative design and reasoning actually support the stated conclusions:

- **Coverage & Discovery:** Check scope framing, source-family breadth, source independence (catching echo chambers sharing one upstream press release or dataset), candidate-discovery coverage, and explicit inclusion/rejection criteria.
- **Analytical & Comparative Rigor:** Inspect definitions, historical baselines, comparison groups, selection or survivorship bias, treatment of credible alternative explanations, internal analytical consistency, and explicit uncertainty calibration. Flag conclusions that outrun the cited evidence or demonstrate premature narrowing/exclusion in the visible record.
- **Visible Output Weakness Vs. Unobservable Process:** Judge strictly from the visible artifact, citations, and reachable sources. Never claim an unobservable internal research step (such as unlogged searches or private vetting passes) did or did not occur; distinguish a defect established in the output from an unverified inference about the underlying process (label unexposed process checks as **Not assessable from artifact**).
- **Targeted Reperformance:** When stakes justify it, reperform a focused high-risk slice—such as checking the primary source behind a load-bearing claim or testing whether an omitted obvious candidate exists—without turning a targeted audit into an entire replacement research project.

## Usability, Accessibility, And Rendered-Document QA

When presentation affects comprehension, compliance, or downstream use, inspect both semantic structure and rendered geometry:

- **Substantive Usability:** Check logical organization, reading order, audience fit, terminology consistency, clear navigation, effective charts/tables, and whether redundancy clarifies or clutters.
- **Rendered Output Vs. Source Validity:** Source-file validity (clean Markdown, HTML, LaTeX, or OOXML) never proves correct final rendering. Whenever visual/rendering inspection tools or exported pages are available, inspect the actual rendered output—especially **after substantive text or table edits**, which frequently introduce layout regressions. When only source text is available, explicitly mark visual layout as **Not assessable from source text alone**.
- **Post-Edit Layout & Navigation Defect Checks:**
  - Pagination & geometry: **orphans** (isolated first line at page bottom), **widows** (isolated last line at page top), awkward heading splits, clipped or overflowing tables/charts, overlapping frames, and truncated labels.
  - Navigation sync: Table of Contents page numbers, figure/table numbering, internal cross-references (`See Section X`), headers/footers, and broken links after sections move or resize.
  - Accessibility basics (WCAG 2.1/2.2 AA when relevant): Semantic heading hierarchy and logical reading order, concise alt-text for informative visuals, legible luminance contrast (`>= 4.5:1` for normal text), and clean reflow/scaling.
- **Style Preservation:** Separate substantive usability/rendering defects from cosmetic taste. Respect the user's requested voice and intentional visual design; avoid rewriting an appropriately styled document into a house voice when the requested audit scope is substantive.
