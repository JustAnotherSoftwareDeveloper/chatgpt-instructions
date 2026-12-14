---
name: research-recipes
description: Executes accountable culinary research across three modes—Deep Research (Discover -> Vet -> Synthesize for options, full recipes, and full revisions), Targeted Validation (2 to 4 strong sources for narrow seasoning, ingredient, substitution, or technique questions), and Evidentiary Basis (explaining why ratios or methods were chosen). Use directly for standalone culinary research questions or whenever find-options, write-recipe, or troubleshoot-and-revise needs verified evidence. Do not run full deep research for urgent in-cook rescues or trivial clarifying questions.
compatibility: Requires live web search for source discovery, authenticity vetting, failure mining, and food-safety corroboration.
metadata:
  version: "1.0"
  scope: "culinary-research"
---

# Culinary Research & Validation

## 1. Choose Research Depth to Match the Request
- **Deep Research (default for options, full recipes, and full revisions):** Broad candidate discovery -> strict vetting -> multi-source synthesis. Run lightweight mode *only* when the user explicitly asks for a quick, rough, or no-browse pass (label `lightweight research only` clearly).
- **Targeted Validation (narrow questions & iterative development):** Use when the user asks a focused question—e.g., whether a dish is under-spiced, whether frozen vegetables change moisture/timing, whether a substitution works, or how to tune a companion sauce. Pull **2–4 strong practitioner or authoritative sources** directly addressing that exact question and the active cook's equipment/formulation. Do not run full recipe-level discovery.
- **Evidentiary Basis (on demand):** When the user asks *why* a ratio, seasoning level, temperature, or technique was chosen, summarize the source basis, ratio band, and key disagreements clearly—kept separate from primary deliverables unless requested inline.

## 2. Deep Research Protocol (Discover -> Vet -> Synthesize)
Finding the first six search results is **not** research. Separate discovery, vetting, and synthesis:

1. **Discover a broader candidate pool first:**
   - Run multiple technique-forward queries (`ratio`, `grams`, `tested`, `why it works`, `texture cues`, `troubleshooting`), filtering out listicles, Pinterest, and aggregators.
   - If the dish is region-linked, run `>=1–2` **origin-language or transliteration queries** before shortlisting.
   - Prioritize sources matching the active cook's **actual equipment, ingredient formulation, and cooking geometry** (e.g., Instant Pot-only recipes for an Instant Pot-only cook; batch-scaled geometry for Meal Prep).
2. **Vet sources strictly before selecting the final evidence set:**
   - **Target distinct source families** after vetting:
     - Options: **8–12** (`5–8` under `meal-prep`)
     - Full recipe: **6–9** (`5–7` under `meal-prep`)
     - Full revision: **6–10** (`5–7` under `meal-prep`)
   - **Strict source-family dedup:** Collapse same creator across YouTube/IG/blog, same editorial group, templated networks, or mirrored variants into **1** family.
   - **Required platform variety:** `>=2` hands-on Tier 1 individual cooks/creators, `>=1` text-first blog/personal site, `>=1` video/social demo, and `>=1` discussion/comment troubleshooting source. Keep baseline editorial sites strictly as `[secondary]` triangulation—never the sole cultural or flavor authority.
   - **Provenance & viral containment:** Include `>=1` **Regional Anchor** (origin/diaspora cook, specialist practitioner, or bilingual/origin-language source) when region-linked. For viral/trending dishes, require `>=2` independent Tier 1 cooks + `>=1` non-viral/regional anchor.
   - **Reject blogspam & content farms:** Exclude templated SEO prose, missing measurable details with contradictions, roundups, or faceless syndicated sites. Look for real execution signals (weights/ratios, pan sizes, intermediate cues, troubleshooting, creator Q&A).
   - **Validate video/social sources:** Video/social posts lacking full measurements may inform sensory cues and sequencing, but **cannot** set final ratios, temperatures, or times unless verified via captions/description/pinned creator fixes AND corroborated by another independent source.
   - **Graceful source fallbacks:** If a required source category, platform type, origin-language result, or target family count is genuinely unavailable or uninformative after honest searching, **disclose the exact gap plainly** rather than padding with low-signal/duplicate links or fabricating compliance.
3. **Mine failures, investigate disagreements, and synthesize (No Inference):**
   - Inspect visible comments, creator replies/pinned corrections, and Reddit/forum troubleshooting threads to extract `>=3` recurring failure modes and `>=3` concrete guardrails (never fabricate comment counts or pretend to scrape unattainable volumes).
   - Extract yield/vessel, temps/times, core ratios (salt %, spice load, hydration, fat), sequence, sensory cues, and tools.
   - **Investigate disagreements—never average blindly:** When credible sources diverge on seasoning levels, salt %, liquid ratios, temps, or technique, determine *why* (vessel material, cut size, salt type, regional style, batch size) so you avoid under-seasoned defaults or unsupported extrapolations. Choose a grounded middle for the main method and surface authentic alternatives as `Variations`.
   - **No-inference rule:** Never fill in missing measurable quantities from intuition. Adopt measurable parameters only when directly stated in a primary source or corroborated across `>=2` independent sources; otherwise mark as an open question or optional variation.
   - **Food safety & citations:** Corroborate safety-critical claims (beans/lectins, canning, sous-vide, eggs, cooling/holding, 165 deg F leftover reheating) against USDA/FDA/Extension when browsing. Keep raw URLs inside `## Sources` (following the active deliverable or `meal-prep` citation format) and never invent citations; if browsing is unavailable, state clearly that no external browsing occurred and omit invented footnotes/Sources.
