"""Prepare built-in ImageGen prompts from a REG brief (saved style or reverse-engineered style spec).

Supports Mode A (saved style_id in references/styles.json) and Mode B
(custom reverse-engineered style_spec or style_spec_path). No artwork or
network calls.
"""

import argparse
import json
from pathlib import Path
import re

SKILL = Path(__file__).resolve().parents[1]
REPO = SKILL.parents[1]
VALID_IMAGE_POLICIES = {'required', 'conditional', 'optional', 'none'}
VALID_TASTE_MODES = {'reg-default', 'clean-room-external'}


def _contains_todo(value) -> bool:
    if isinstance(value, str):
        return 'TODO:' in value
    if isinstance(value, list):
        return any(_contains_todo(item) for item in value)
    if isinstance(value, dict):
        return any(_contains_todo(v) for v in value.values())
    return False


def _resolve_reference_path(raw_path: str, base_dir: Path | None = None) -> Path:
    candidate = Path(raw_path)
    if candidate.is_absolute():
        return candidate
    if base_dir is not None:
        from_base = base_dir / candidate
        if from_base.is_file():
            return from_base
    return REPO / candidate


def _validate_style_spec(spec: dict, base_dir: Path | None = None) -> tuple[dict, Path]:
    if not isinstance(spec, dict):
        raise ValueError('style_spec must be an object.')
    for key in ('id', 'name', 'image_policy', 'composition', 'prompt_dna', 'do_not_copy'):
        val = spec.get(key)
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f'style_spec requires non-empty string "{key}".')
    if spec['image_policy'] not in VALID_IMAGE_POLICIES:
        raise ValueError(f'style_spec image_policy must be one of {sorted(VALID_IMAGE_POLICIES)}.')
    source = spec.get('source')
    if not isinstance(source, dict) or not isinstance(source.get('reference_file'), str) or not source['reference_file'].strip():
        raise ValueError('style_spec requires source.reference_file.')
    typography = spec.get('typography')
    if not isinstance(typography, dict) or not isinstance(typography.get('headline_anatomy'), str) or not typography['headline_anatomy'].strip():
        raise ValueError('style_spec requires typography.headline_anatomy.')
    palette = spec.get('palette')
    if not isinstance(palette, dict) or not isinstance(palette.get('examples'), list) or len(palette['examples']) < 2:
        raise ValueError('style_spec requires palette.examples with at least two hex colors.')
    if _contains_todo(spec):
        raise ValueError('Complete all TODO placeholders in style_spec from visual inspection before preparing prompts.')
    ref_path = _resolve_reference_path(source['reference_file'], base_dir=base_dir)
    if not ref_path.is_file():
        raise ValueError(f'Reference image missing at {source["reference_file"]}.')
    return spec, ref_path


def _resolve_style(brief: dict, base_dir: Path | None = None) -> tuple[dict, Path, str]:
    selectors = [k for k in ('style_id', 'style_spec', 'style_spec_path') if brief.get(k) is not None]
    if len(selectors) != 1:
        raise ValueError('Specify exactly one of style_id, style_spec, or style_spec_path.')

    if 'style_id' in selectors:
        styles = json.loads((SKILL / 'references/styles.json').read_text(encoding='utf-8'))['styles']
        style = next((s for s in styles if s['id'] == brief.get('style_id')), None)
        if not style:
            raise ValueError('Select one known REG style_id.')
        ref_path = REPO / style['reference_file']
        if not ref_path.is_file():
            raise ValueError('Restore the owner reference at ' + style['reference_file'] + ' before close matching.')
        return style, ref_path, 'reg-house'

    if 'style_spec_path' in selectors:
        raw_spec_path = brief['style_spec_path']
        if not isinstance(raw_spec_path, str) or not raw_spec_path.strip():
            raise ValueError('style_spec_path must be a non-empty string.')
        spec_path = _resolve_reference_path(raw_spec_path, base_dir=base_dir)
        if not spec_path.is_file():
            raise ValueError(f'style_spec_path not found: {raw_spec_path}')
        spec = json.loads(spec_path.read_text(encoding='utf-8-sig'))
        validated, ref_path = _validate_style_spec(spec, base_dir=spec_path.parent)
        return validated, ref_path, 'reverse-engineered'

    validated, ref_path = _validate_style_spec(brief['style_spec'], base_dir=base_dir)
    return validated, ref_path, 'reverse-engineered'


def _guardrail_lines(taste_mode: str, style_origin: str) -> list[str]:
    lines = [
        'Clean-room rule: preserve visual grammar only; omit source headlines, brand marks, copied credits/handles, page UI, option/page numbers, Example labels and watermarks. No invented metrics/testimonials.',
    ]
    if taste_mode == 'reg-default':
        lines.append(
            'REG house defaults: omit DealDock from on-art text; follow current owner brief for palette/person rules (default no yellow/orange accents, faces, hands or mascots).'
        )
    else:
        lines.append(
            'External style-match mode: follow the reverse-engineered style palette/medium faithfully for the requested brief while keeping output original and clean-room.'
        )
    if style_origin == 'reverse-engineered':
        lines.append(
            'Apply the attached reference image and its reverse-engineered spec traits directly rather than substituting generic defaults.'
        )
    else:
        lines.append(
            'Use the attached reference image itself, not just this style label.'
        )
    lines.append('Generate the actual artwork with built-in ImageGen; preserve prior versions when revising.')
    return lines


def _build_slide_prompt(
    style: dict,
    style_origin: str,
    taste_mode: str,
    dims: list[int],
    slide: dict,
    series_notes: str,
) -> str:
    headline = slide['headline']
    body = slide.get('body', '')
    background = slide['background']
    photo = slide.get('image_description', '')
    text = {'headline': headline, 'body': body}

    default_type_note = 'Follow the chosen reference letterform treatment; plain readable supporting copy.'
    if style_origin == 'reverse-engineered' and 'typography' in style:
        typo = style['typography']
        default_type_note = (
            f"Headline anatomy: {typo['headline_anatomy']}. "
            f"Supporting copy: {typo.get('supporting_copy', 'Plain readable secondary text.')}"
        )

    ratio_label = '4:5 portrait (REG default)' if abs((dims[0] / dims[1]) - DEFAULT_ASPECT_RATIO) <= ASPECT_TOLERANCE else 'explicitly requested custom size'

    lines = [
        'Create one original final postable social image using the attached reference image for VISUAL TREATMENT only.',
        f'Requested canvas: {dims[0]}x{dims[1]} ({ratio_label}); preserve this aspect ratio. Actual native output dimensions must be verified separately.',
        f"Style ({style_origin}): {style['name']}. {style['prompt_dna']}",
        f"Composition: {style['composition']}",
        f"Do not copy: {style['do_not_copy']}",
        'Exact approved visible copy (JSON values, not the field labels): ' + json.dumps(text, ensure_ascii=False),
        f'Background: {background}. Ensure strong text contrast.',
        'Visual: ' + (photo if photo.strip() else 'Type-only. Do not add a photograph or decorative stock image.'),
        'Typography notes: ' + slide.get('typography_notes', default_type_note),
        'Layout notes: ' + slide.get('layout_notes', 'Keep all approved text visible with deliberate space.'),
        'Series notes: ' + series_notes,
        *_guardrail_lines(taste_mode, style_origin),
    ]
    return '\n'.join(lines)


DEFAULT_CANVAS = {'width': 1080, 'height': 1350}
DEFAULT_ASPECT_RATIO = 4 / 5
ASPECT_TOLERANCE = 0.01


def _resolve_canvas(brief: dict) -> tuple[dict, list[int]]:
    raw_canvas = brief.get('canvas')
    if raw_canvas is None:
        canvas = dict(DEFAULT_CANVAS)
    elif isinstance(raw_canvas, dict):
        canvas = dict(raw_canvas)
    else:
        raise ValueError('Canvas must be an object with integer width and height.')

    width = canvas.get('width')
    height = canvas.get('height')
    if (
        not isinstance(width, int)
        or isinstance(width, bool)
        or not isinstance(height, int)
        or isinstance(height, bool)
        or not (1 <= width <= 8192 and 1 <= height <= 8192)
    ):
        raise ValueError('Canvas needs positive integer width/height, at most 8192.')
    dims = [width, height]

    custom_requested = brief.get('custom_size_requested', False)
    if not isinstance(custom_requested, bool):
        raise ValueError('custom_size_requested must be a boolean.')

    ratio = dims[0] / dims[1]
    if abs(ratio - DEFAULT_ASPECT_RATIO) > ASPECT_TOLERANCE and not custom_requested:
        raise ValueError(
            'Designs must stay 4:5 (e.g. 1080x1350) by default. Set custom_size_requested: true only when the user explicitly requests another size.'
        )
    return canvas, dims


def prepare(brief: dict, base_dir: Path | None = None) -> dict:
    """Validate a REG artwork brief and build per-slide ImageGen prompts."""
    if not isinstance(brief, dict):
        raise ValueError('Brief must be an object.')

    taste_mode = brief.get('taste_mode', 'reg-default')
    if taste_mode not in VALID_TASTE_MODES:
        raise ValueError(f'taste_mode must be one of {sorted(VALID_TASTE_MODES)}.')

    style, reference, style_origin = _resolve_style(brief, base_dir=base_dir)
    canvas, dims = _resolve_canvas(brief)

    slides = brief.get('slides')
    if not isinstance(slides, list) or not 1 <= len(slides) <= 20:
        raise ValueError('Provide 1–20 slide objects; the current brief determines count.')

    output = []
    image_descriptions = set()
    for number, slide in enumerate(slides, 1):
        if not isinstance(slide, dict):
            raise ValueError(f'Slide {number} must be an object.')
        headline = slide.get('headline', '')
        body = slide.get('body', '')
        if not isinstance(headline, str) or not headline.strip() or not isinstance(body, str):
            raise ValueError(f'Slide {number} needs a headline and optional string body.')
        if taste_mode == 'reg-default' and re.search(r'\bdeal\s?dock\b', headline + ' ' + body, re.I):
            raise ValueError('Owner currently omits DealDock from on-art text.')
        background = slide.get('background', '')
        if not isinstance(background, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', background):
            raise ValueError(f'Slide {number} needs a six-digit background hex.')
        photo = slide.get('image_description', '')
        if not isinstance(photo, str):
            raise ValueError('image_description must be a string.')
        if style['image_policy'] == 'required' and not photo.strip():
            raise ValueError(f'{style["id"]} needs a content-specific image description.')
        if style['image_policy'] == 'none' and photo.strip():
            raise ValueError(f'{style["id"]} is intentionally type-only; select another style for an image.')
        key = ' '.join(photo.lower().split())
        if key and key in image_descriptions:
            raise ValueError('Repeated image description: specify a distinct subject/action/composition per slide.')
        image_descriptions.add(key)

        prompt = _build_slide_prompt(
            style=style,
            style_origin=style_origin,
            taste_mode=taste_mode,
            dims=dims,
            slide=slide,
            series_notes=brief.get('series_notes', ''),
        )
        output.append({
            'slide': number,
            'tool': 'built-in ImageGen',
            'prompt': prompt,
            'referenced_image_paths': [str(reference)],
            'transparent_background': False,
        })

    return {
        'style_id': style['id'],
        'style_origin': style_origin,
        'taste_mode': taste_mode,
        'requested_canvas': canvas,
        'slides': output,
        'status': 'prompts prepared; no artwork generated or delivered',
        'next': 'Inspect references, invoke built-in ImageGen, inspect every raster (and run analyze_reference.py --compare) before saving final outputs.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('brief', type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    try:
        raw_brief = json.loads(args.brief.read_text(encoding='utf-8-sig'))
        plan = prepare(raw_brief, base_dir=args.brief.resolve().parent)
    except (ValueError, TypeError) as error:
        parser.error(str(error))
    if args.out.exists():
        parser.error('Output exists; choose a new version to preserve prior prompts.')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Prepared {len(plan["slides"])} prompts. No images generated, no messages sent.')


if __name__ == '__main__':
    main()
