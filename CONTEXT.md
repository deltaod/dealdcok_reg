# REG: handoff for another AI

Updated 13 December 2026, Asia/Calcutta. Read this first, then `skills/reg/SKILL.md` and `skills/reg/references/reverse-engineering-protocol.md`. This is the current user's design-skill project, separate from the DealDock application repository.

## Owner goal

Build **REG (Reverse Engineer Graphics)**—an image-design equivalent of [Reverse Engineer Anything (REA)](https://github.com/NabilRFG12/Reverse-Engineer-anything)—stored in `C:/Users/Nahush Patel/Desktop/REG` (`skills/reg/`, frontmatter name `reg`, invocation `$reg`).

REG has two integrated capabilities:
1. **Our own saved style library (Mode A):** Apply DealDock's 7 saved REG visual recipes (`references/styles.json`) and font taste pool (`private-references/fonts/`) to approved future content.
2. **Reverse-engineer any supplied image style (Mode B):** When anyone supplies *any* reference image, run an evidence-first, clean-room reverse-engineering pipeline (`analyze_reference.py` -> visual deconstruction -> `style-spec.json` -> `prepare_plan.py` -> built-in ImageGen -> `analyze_reference.py --compare` + `visual-checks.md`) to regenerate original content in that exact visual treatment without copying source text, brands, or faces.

Prepare the repo locally for GitHub; the owner will supply the destination GitHub repository link. Do not recreate the old `REI` name.

## Owner instructions summary

- Learn from existing design-system architecture (`huashu-design`, local `image-kit`) AND adapt the `NabilRFG12/Reverse-Engineer-anything` (REA) evidence-first, clean-room workflow for images.
- Include our own REG taste/style pool AND support reverse-engineering & regenerating any image style anyone supplies.
- Design-only setup scope: do not invent carousel topics, claims, captions, generated artwork, Telegram messages, or schedules during setup. Future content comes from approved briefs.
- Maintain a clear handoff document (`CONTEXT.md`) so any AI resuming work immediately understands the architecture, rules, and verified state.

## What has been examined

- Existing DealDock image workflow: Huashu Design (`3.5.0`), DealDock image-post router, and local `VIDEO EDITOR/tools/image-kit/`.
- `NabilRFG12/Reverse-Engineer-anything` (REA) architecture: scouting, evidence collection (separating hard facts from hypotheses), clean-room specification, reconstruction, and verification loop.
- See `skills/reg/references/architecture-study.md` for full details and adaptations.

## Saved design references and image rules (Mode A)

Raw screenshot files are unchanged under `private-references/designs/` (excluded from Git). `references/styles.json`, `style-recipes.md`, and `sources.json` contain portable recipes and provenance.

| ID | Original image | What to preserve | Image requirement and kind |
| --- | --- | --- | --- |
| micro-doodle-photo | 01_micro-doodles-board.png | tactile photograph plus small interactive ink marks | required: actual content-related object photograph; sparse contextual doodles; not four-panel board |
| editorial-cutout | 02_editorial-cutout.png | bold sans hierarchy, white space, oversized isolated diagonal cutout | required: original relevant object/equipment/faceless cutout; source seated figure/book not default |
| newsprint-collage | 03_newsprint-cutout.png | faint print texture, bold stacked hierarchy, accent disk, paper-edge cutout | required: relevant monochrome object/illustration; source face/count/topic not default |
| retro-editorial | 04_retro-editorial.png | heavy sans with thin italic serif, grainy monochrome, paired lower subjects | conditional: relevant object pairing/story scene; type-only valid if brief asks; source portraits not default |
| jumbo-type | 05_jumbo-type.png | huge rounded letters, controlled tilts/overlap, cream/deep field | none: type is the hero; do not force a stock photo or copied CTA/part number |
| cinematic-composite | 06_cinematic-composite.png | expressive type, dramatic original hero, coherent scene lighting/depth | required: relevant original photo composite; no automatic helmet/ocean/birds |
| playful-display | 07_playful-type.png | wide heavy sculptural lettering, irregular baseline, dark field | optional: type-only or tiny meaning-bearing object illustration; no automatic cartoon eyes/mascot/orange |

Three uninspected Instagram links are saved in `references/sources.json` (`DeFTomlkZyP`, `Db8y5rFAhT9`, `DdDrRzzCMBo`). Direct web access failed; do not invent unseen slides.

## Typography references

Five supplied screenshots are preserved at `private-references/fonts/` (`01_fun-fonts-overview.png`, `02_molen-friend-demo.png`, `03_aloha-nineties.png`, `04_lova-bold.png`, `05_mocka-labelled-specimen.png`). They are visual references only—no font binaries installed, no commercial licences verified. Do not claim an ImageGen raster proves a loaded font file.

## Current authorisation and taste

- Use **built-in ImageGen** for all actual artwork/edits/composites; no code-drawn HTML/CSS/SVG/canvas/Pillow artwork, paid-image API, or CLI fallback. `scripts/analyze_reference.py` uses Pillow purely read-only for measurements and visual diffing.
- Saveable images; ordered Telegram album plus native review/change card when delivery is requested/standing-authorised, no ZIPs. Do not send anything during skill setup.
- **Default 4:5 canvas rule:** All designs must stay **4:5 (`1080x1350`)** by default; only change dimensions/aspect ratio when the owner explicitly requests another size (`custom_size_requested: true` in `brief.json`).
- **Taste modes in `prepare_plan.py`:**
  - `reg-default`: No `DealDock` name/logo/watermark on art; no floating `Example` labels; faceless preference and non-product yellow/orange restrictions enforced.
  - `clean-room-external`: Used when a user wants a faithful clean-room reproduction of an external reference image's style without DealDock-specific palette blocks—still strictly strips source headlines, brands, handles, watermarks, and unverified claims.
- Sparse copy, expressive typography, context-relevant images. Distinct images per carousel slide; never repeat the same creator desk photo on every slide.
- Whole-design favourites remain dormant for other posts unless explicitly requested.
- A cover pick or explicit full-build instruction authorises the full planned build without another design question; new cover choice requests use four distinct options + numbered preview board (1–4). Never approve or publish for the owner.

The prior five-slide video-reuse carousel is already complete (Telegram Review card 883, album 884–888). Do not resend or rebuild it as part of REG setup.

## Implementation status and verification

Implemented:
- Skill entrypoint (`skills/reg/SKILL.md`), Codex UI metadata (`skills/reg/agents/openai.yaml`).
- REA-for-Images protocol (`skills/reg/references/reverse-engineering-protocol.md`), custom style-spec schema (`skills/reg/references/style-spec-schema.json`), dual-mode brief schema (`skills/reg/references/brief-schema.json`), Mode A/B JSON examples (`skills/reg/references/examples/`), updated `visual-checks.md` and `architecture-study.md`.
- Seven house style recipes (`styles.json`, `style-recipes.md`), `sources.json`, `typography.md`.
- Read-only image analyzer, clean-room spec scaffolder, and `--compare` diff helper (`skills/reg/scripts/analyze_reference.py`).
- Dual-mode brief validator & prompt builder (`skills/reg/scripts/prepare_plan.py`) supporting both `style_id` and custom `style_spec` / `style_spec_path`.
- Style catalogue promoter (`skills/reg/scripts/catalogue_style.py`) to save verified reverse-engineered styles into `styles.json`.
- Automated unit & CLI tests (`skills/reg/scripts/test_prepare_plan.py`).

Verified on 13 December 2026:
- `python -m unittest discover -s skills/reg/scripts -p "test_*.py" -v` — 15 tests ran and passed (`OK`).
- Read-only smoke test of `analyze_reference.py` against `private-references/designs/02_editorial-cutout.png` — returned exact dimensions `[622, 745]`, clustered palette (`#FEFEFE`, `#151412`, `#7B7774`, `#E53B2D`, `#CDCBC9`, `#312F2D`), `near_white_share` `0.7702`, and 3x3 spatial activity grid.
- Local Git repository initialized (`git init`) with remote `https://github.com/deviljitu1/REG.git`, with `.gitignore` excluding `.agents/`, `pyrefly.toml`, `private-references/`, `projects/`, and caches.

Pending:
- Link `skills/reg` into Codex (`.agents/skills/reg` for this repo and/or `%USERPROFILE%\.codex\skills\reg` globally — Windows junction creation requires running outside the sandbox).
