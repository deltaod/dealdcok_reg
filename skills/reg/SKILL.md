---
name: reg
description: "REG (Reverse Engineer Graphics): an image-design equivalent of Reverse Engineer Anything (REA). Create social artwork using the owner's saved REG visual styles, or reverse-engineer any supplied reference image into a clean-room style spec and regenerate original artwork in that exact visual treatment."
---

# REG — Reverse Engineer Graphics

Create original social artwork either from **REG's own saved visual taste** (Mode A) or by **reverse-engineering any supplied reference image** into a clean-room style specification and regenerating it via built-in ImageGen (Mode B). Screenshot text, claims, handles and visible brands are reference material only—never copy them into outputs.

## Choose your mode

- **Mode A — Saved REG House Styles:** Use when the user asks for REG, DealDock artwork, or one of the 7 curated styles in [the style catalogue](references/styles.json) and [style recipes](references/style-recipes.md).
- **Mode B — Reverse-Engineer Any Supplied Style:** Use when the user provides a new reference image and asks to match, clone the style of, or reverse-engineer it. Follow [the reverse-engineering protocol](references/reverse-engineering-protocol.md) end-to-end.

## Core workflow (REA-for-Images)

1. **Intake & Scout:** Establish slide count, approved copy, and mode (`style_id` for Mode A, or target image path for Mode B). **Always default to 4:5 (`1080x1350`)**—only switch dimensions/aspect ratio when explicitly requested by the user (`custom_size_requested: true`). Run read-only `scripts/analyze_reference.py <image>` to collect native dimensions, aspect ratio, dominant hex palette, luminance spread, and 3x3 spatial density. If the user is only collecting references, save and catalogue them without generating posts.
2. **Evidence-Backed Deconstruction:** Open and visually inspect the actual reference image.
   - For Mode A, read its recipe in [style recipes](references/style-recipes.md).
   - For Mode B, run `scripts/analyze_reference.py <image> --scaffold <style-spec.json> --id <id> --name "<Name>"`, then visually inspect the image to replace all `TODO:` fields with observed hierarchy, typographic anatomy, medium/texture, layout anchors, and an explicit `do_not_copy` clean-room exclusion list. Keep observed facts separate from hypotheses.
   - For multi-panel reference boards, isolate **one** panel's treatment—never recreate the board itself. Links whose contents could not be viewed remain uninspected.
3. **Clean-Room Brief & Content Binding:** Write a compact design brief matching [brief schema](references/brief-schema.json). Lock the type system, spacing language, image treatment, and palette family across a carousel. Give every slide a distinct, content-relevant `image_description`; never reuse the reference's subject by default or repeat the same desk photo. Select `taste_mode`:
   - `reg-default` (default for DealDock/REG work): enforces unbranded, faceless, and current palette guardrails.
   - `clean-room-external`: reproduces a user-supplied style's color/subject grammar faithfully while still stripping copied source text, brands, handles, and watermarks.
4. **Prompt Preparation & ImageGen:** Resolve helper scripts relative to this skill directory (`scripts/analyze_reference.py`, `scripts/prepare_plan.py`, `scripts/catalogue_style.py`) so `$reg` works even when Codex is invoked from another workspace. Run `scripts/prepare_plan.py <brief.json> --out <prompts.json>` to validate the brief and style spec and generate per-slide prompts. Invoke the **built-in ImageGen tool** for all actual artwork, edits, composites, preview boards, and canvas fixes, passing both the prompt and the actual reference image (plus the approved cover image once selected for a carousel). If the active Codex session has no ImageGen tool available, stop after preparing and validating the prompt plan and report the missing ImageGen capability instead of substituting code-drawn artwork. **Never** use HTML/CSS/SVG/canvas/Pillow to draw artwork or use CLI/paid-image fallbacks.
5. **Cover Options vs. Direct Build:** For a new choice request, produce four distinct cover directions and one numbered preview board; options' full-size images form one album. A selected cover or explicit full-build request authorises the full planned build without another style choice. Keep option numbers and labels off final images.
6. **Verify & Diff Loop:** Run `scripts/analyze_reference.py --compare <reference> <generated>` and inspect every generated raster visually against [visual checks](references/visual-checks.md). Verify hierarchy, type anatomy, composition anchors, exact approved copy, zero clean-room leakage (no copied source headlines/brands/handles/UI), and native dimensions. Revise concrete mismatches through ImageGen while preserving prior versions.
7. **Catalogue, Archive & Authorised Delivery:** If the owner asks to keep a reverse-engineered style permanently, run `scripts/catalogue_style.py <style-spec.json>` to add it to [the style catalogue](references/styles.json) and [brief schema](references/brief-schema.json). Save `design-brief.json`, any custom `style-spec.json`, exact prompts, reference paths, versions, and `quality-review.md`. For an authorised delivery, use the existing Telegram Review integration (one ordered album plus native review/change card, no ZIPs) and update sheet/source records. Never approve or publish on the owner's behalf.

## Owner taste and boundaries

- **Default 4:5 Canvas:** Always generate in **4:5 (`1080x1350`)** unless the user explicitly requests another size/aspect ratio (`custom_size_requested: true` in `brief.json`). Even if an external reference image uses 1:1 or 9:16, adapt the composition cleanly to 4:5 by default.
- **REG House Signature:** Large expressive typography, short copy, deliberate negative space, strong content-relevant imagery, and art-directed composition. Do not default every project to the same cream serif template.
- **Unbranded Default (`reg-default`):** Omit DealDock, advertiser logos, handles, wordmarks, substitute branding, creator credits copied from references, and floating `Example` labels on artwork. Keep necessary fictional/example context in captions or source notes.
- **Faceless & Palette Rules (`reg-default`):** Prefer faceless creator objects/scenes. Source portraits, mascots, birds, illustrated faces, and orange/yellow sample accents demonstrate reference treatment—not permission to insert them into DealDock artwork unless an explicit brief overrides them.
- **Font Honesty:** Font screenshots in `private-references/fonts/` are a visual reference pool, not installed font files. See [typography](references/typography.md). Never claim ImageGen loaded a verified font binary or commercial licence.
- **Dormant Favourites:** Saved whole-design favourites remain dormant for other posts unless explicitly requested.
- **No Unseen Claims:** Original screenshots live at repository-root `private-references/` (excluded from Git). Never claim an uninspected image or URL has been verified.

## Supporting resources

- [Reverse-engineering protocol](references/reverse-engineering-protocol.md): 5-phase REA-for-Images pipeline, clean-room boundary, and mode routing.
- [Style spec schema](references/style-spec-schema.json): JSON schema for any reverse-engineered visual style.
- [Brief schema](references/brief-schema.json): JSON schema supporting both saved `style_id` and custom `style_spec` / `style_spec_path`.
- [Style catalogue](references/styles.json) & [Style recipes](references/style-recipes.md): REG's seven saved house style families and visual recipes.
- [Typography](references/typography.md): saved font references and exact-family limits.
- [Visual checks](references/visual-checks.md): reference-to-result inspection, clean-room leakage audit, and diff checklist.
- [Sources](references/sources.json): saved screenshots and inspection status.
- [Architecture study](references/architecture-study.md): synthesis of Huashu/image-kit and `NabilRFG12/Reverse-Engineer-anything` (REA).
- `scripts/analyze_reference.py`: read-only image evidence extractor, style-spec scaffolder, and `--compare` visual diff tool.
- `scripts/prepare_plan.py`: dual-mode brief validator and ImageGen prompt builder.
- `scripts/catalogue_style.py`: validates and promotes a reverse-engineered `style-spec.json` into `styles.json`.
- `references/examples/`: copy-ready [Mode A house brief example](references/examples/house-brief.example.json) and [Mode B reverse-engineered spec example](references/examples/reverse-engineered-spec.example.json).
