# REG (Reverse Engineer Graphics)

An **image-design equivalent of [Reverse Engineer Anything (REA)](https://github.com/NabilRFG12/Reverse-Engineer-anything)** built for **OpenAI Codex (`$reg`)**. It combines DealDock's own saved visual styles **with** an evidence-first, clean-room pipeline to reverse-engineer and regenerate *any* user-supplied image style.

## Dual Capabilities

1. **Mode A — REG's Own Saved Styles:** Seven curated house visual treatments (`micro-doodle-photo`, `editorial-cutout`, `newsprint-collage`, `retro-editorial`, `jumbo-type`, `cinematic-composite`, `playful-display`) paired with the owner's typography taste pool.
2. **Mode B — Reverse-Engineer Any Supplied Image:** Pass any reference screenshot through REG's 5-phase REA-for-Images loop:
   - **Phase 1 (Scout & Measure):** `scripts/analyze_reference.py` extracts native dimensions, aspect ratio, dominant hex palette, luminance spread, and a 3x3 spatial activity grid.
   - **Phase 2 (Visual Deconstruction):** Separate observed pixel/layout/type facts from design hypotheses.
   - **Phase 3 (Clean-Room Spec):** Scaffold and complete a validated `style-spec.json` (`references/style-spec-schema.json`) that keeps visual grammar while stripping source text, logos, handles, faces, and watermarks (`do_not_copy`). Optionally promote it into `references/styles.json` via `scripts/catalogue_style.py`.
   - **Phase 4 (Regenerate):** `scripts/prepare_plan.py` combines either a saved `style_id` or custom `style_spec` / `style_spec_path` with a new content brief (`reg-default` or `clean-room-external` taste mode) for built-in ImageGen.
   - **Phase 5 (Verify & Diff):** `scripts/analyze_reference.py --compare` + `references/visual-checks.md` verify dimensions, palette distance, whitespace balance, and zero clean-room leakage.

## Using with Codex (`$reg`)

Codex discovers skills from `.agents/skills/` inside the active repository or from `$HOME/.codex/skills/` globally (`SKILL.md` + `agents/openai.yaml`). Keep this repository on disk and link `skills/reg`—never copy detached files, so relative references and `private-references/` stay connected:

* **Repo-local Codex discovery** (link `.agents/skills/reg`, gitignored):
  * Windows PowerShell: `New-Item -ItemType Directory -Force .agents\skills | Out-Null; New-Item -ItemType Junction -Path .agents\skills\reg -Target "$PWD\skills\reg"`
* **Global Codex discovery** (use `$reg` from any workspace, such as the DealDock repo):
  * Windows PowerShell: `New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills" | Out-Null; New-Item -ItemType Junction -Path "$env:USERPROFILE\.codex\skills\reg" -Target "C:\Users\Nahush Patel\Desktop\REG\skills\reg"`
  * macOS / Linux: `mkdir -p "$HOME/.codex/skills" && ln -s "$PWD/skills/reg" "$HOME/.codex/skills/reg"`

Invoke with `$reg` in Codex. Actual artwork uses Codex's built-in ImageGen (`SKILL.md` forbids code-drawn HTML/CSS/SVG/canvas/Pillow artwork). `analyze_reference.py` only inspects images read-only.

## Structure

- `skills/reg/SKILL.md`: Codex skill entrypoint (`$reg`).
- `skills/reg/agents/openai.yaml`: Codex UI metadata (`display_name`, `short_description`, `default_prompt`).
- `skills/reg/references/`: reverse-engineering protocol, style-spec & brief schemas, Mode A/B JSON examples (`examples/`), seven house recipes, font notes, source records, visual QA checks, and architecture study.
- `skills/reg/scripts/analyze_reference.py`: read-only Pillow analyzer, clean-room spec scaffolder, and reference-vs-generated diff helper.
- `skills/reg/scripts/prepare_plan.py`: dual-mode brief validator and ImageGen prompt builder (no image rendering or external API calls).
- `skills/reg/scripts/catalogue_style.py`: validates and promotes a reverse-engineered `style-spec.json` into `references/styles.json`.
- `skills/reg/scripts/test_prepare_plan.py`: automated unit & CLI tests.
- `private-references/designs/`: seven owner-supplied design screenshots, saved locally and excluded from Git.
- `private-references/fonts/`: five font reference screenshots, saved locally and excluded from Git (no font binaries installed).
- `projects/`: local work and validation output, excluded from Git.

## GitHub preparation

The skill and documentation are prepared locally; `.gitignore` excludes `.agents/`, `private-references/`, `projects/`, credentials, and caches. No screenshots, generated client work, credentials, or font binaries are staged for upload. See `skills/reg/references/architecture-study.md` for studied sources and adaptations.
