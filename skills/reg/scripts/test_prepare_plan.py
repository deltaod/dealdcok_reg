"""Validate REG's dual-mode prompt planner, reference analyzer, catalogue promoter, and examples."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

from analyze_reference import analyze_image, compare_images, scaffold_style_spec
from catalogue_style import promote_style
from prepare_plan import REPO, SKILL, prepare

SAMPLE_REF = REPO / 'private-references/designs/02_editorial-cutout.png'
SCRIPTS_DIR = SKILL / 'scripts'


class PlanTests(unittest.TestCase):
    def brief(self, style='editorial-cutout'):
        return {
            'style_id': style,
            'canvas': {'width': 1080, 'height': 1350},
            'slides': [{
                'headline': 'Internal check',
                'background': '#FEFEFE',
                'image_description': 'A distinct original creator microphone cutout.',
            }],
        }

    def custom_spec(self, reference_file='private-references/designs/02_editorial-cutout.png'):
        return {
            'id': 'custom-poster',
            'name': 'Custom Poster Style',
            'origin': 'reverse-engineered',
            'source': {
                'reference_file': reference_file,
                'inspection_status': 'visually inspected and measured',
            },
            'image_policy': 'required',
            'composition': 'Upper-left headline over clean negative space with bottom-right cutout.',
            'typography': {
                'headline_anatomy': 'Heavy geometric grotesk, tight leading.',
                'supporting_copy': 'Small neutral sans.',
                'font_identity_verified': False,
            },
            'palette': {
                'background_role': 'Off-white quiet paper field',
                'text_role': 'Near-black ink',
                'examples': ['#FEFEFE', '#1E1E1E'],
            },
            'prompt_dna': 'Crisp editorial contrast with bold sans headline and one isolated cutout.',
            'do_not_copy': 'No source seated person, book, headline or browser arrow.',
        }

    def test_real_reference_is_bound_and_no_artwork_claimed(self):
        result = prepare(self.brief())
        self.assertEqual(result['style_origin'], 'reg-house')
        self.assertTrue(result['slides'][0]['referenced_image_paths'][0].endswith('02_editorial-cutout.png'))
        self.assertIn('no artwork generated', result['status'])

    def test_all_seven_house_styles_and_schema_stay_in_sync(self):
        styles = json.loads((SKILL / 'references/styles.json').read_text(encoding='utf-8'))['styles']
        schema = json.loads((SKILL / 'references/brief-schema.json').read_text(encoding='utf-8'))
        schema_ids = set(schema['properties']['style_id']['enum'])
        self.assertEqual({s['id'] for s in styles}, schema_ids)

        for style in styles:
            self.assertTrue((REPO / style['reference_file']).is_file(), style['reference_file'])
            brief = self.brief(style['id'])
            if style['image_policy'] == 'none':
                brief['slides'][0].pop('image_description')
            result = prepare(brief)
            self.assertEqual(result['style_id'], style['id'])

    def test_example_files_validate_end_to_end(self):
        house_brief = json.loads((SKILL / 'references/examples/house-brief.example.json').read_text(encoding='utf-8'))
        house_plan = prepare(house_brief)
        self.assertEqual(len(house_plan['slides']), 2)

        spec_path = SKILL / 'references/examples/reverse-engineered-spec.example.json'
        rev_plan = prepare({
            'style_spec_path': str(spec_path),
            'taste_mode': 'clean-room-external',
            'canvas': {'width': 1080, 'height': 1350},
            'slides': [{
                'headline': 'Example output check',
                'background': '#FEFEFE',
                'image_description': 'Overhead camera lens cutout on clean paper field.',
            }],
        })
        self.assertEqual(rev_plan['style_origin'], 'reverse-engineered')

    def test_required_image_cannot_be_silently_omitted(self):
        brief = self.brief()
        brief['slides'][0].pop('image_description')
        with self.assertRaises(ValueError):
            prepare(brief)

    def test_type_only_does_not_force_an_image(self):
        brief = self.brief('jumbo-type')
        brief['slides'][0].pop('image_description')
        result = prepare(brief)
        self.assertIn('Type-only.', result['slides'][0]['prompt'])

    def test_duplicate_slide_imagery_is_flagged(self):
        brief = self.brief()
        brief['slides'].append(dict(brief['slides'][0]))
        with self.assertRaises(ValueError):
            prepare(brief)

    def test_unknown_style_and_wrong_canvas_rejected(self):
        with self.assertRaises(ValueError):
            prepare(self.brief('unknown'))
        brief = self.brief()
        brief['canvas']['width'] = 0
        with self.assertRaises(ValueError):
            prepare(brief)

    def test_reverse_engineered_inline_spec_and_external_mode(self):
        brief = {
            'style_spec': self.custom_spec(),
            'taste_mode': 'clean-room-external',
            'canvas': {'width': 1080, 'height': 1350},
            'slides': [{
                'headline': 'DealDock Creator Workflow',
                'background': '#FEFEFE',
                'image_description': 'Overhead mechanical keyboard cutout on quiet paper.',
            }],
        }
        result = prepare(brief)
        self.assertEqual(result['style_id'], 'custom-poster')
        self.assertEqual(result['style_origin'], 'reverse-engineered')
        self.assertEqual(result['taste_mode'], 'clean-room-external')
        self.assertIn('External style-match mode', result['slides'][0]['prompt'])

    def test_reverse_engineered_spec_path_and_todo_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            spec_path = Path(tmp) / 'spec.json'
            spec = self.custom_spec()
            spec['prompt_dna'] = 'TODO: fill after visual inspection'
            spec_path.write_text(json.dumps(spec), encoding='utf-8')
            brief = {
                'style_spec_path': str(spec_path),
                'canvas': {'width': 1080, 'height': 1350},
                'slides': [{
                    'headline': 'Ship faster',
                    'background': '#FEFEFE',
                    'image_description': 'Studio lens cutout on white field.',
                }],
            }
            with self.assertRaises(ValueError):
                prepare(brief)

            spec['prompt_dna'] = 'Crisp editorial cutout with sharp directional shadow.'
            spec_path.write_text(json.dumps(spec), encoding='utf-8')
            result = prepare(brief)
            self.assertEqual(result['style_id'], 'custom-poster')

    def test_multiple_style_selectors_rejected(self):
        brief = self.brief()
        brief['style_spec'] = self.custom_spec()
        with self.assertRaises(ValueError):
            prepare(brief)

    def test_reg_default_blocks_dealdock_on_art_text(self):
        brief = self.brief()
        brief['slides'][0]['headline'] = 'DealDock Launch'
        with self.assertRaises(ValueError):
            prepare(brief)

    def test_canvas_defaults_to_4_5_and_blocks_unrequested_ratio(self):
        brief = self.brief()
        brief.pop('canvas')
        result = prepare(brief)
        self.assertEqual(result['requested_canvas'], {'width': 1080, 'height': 1350})
        self.assertIn('4:5 portrait (REG default)', result['slides'][0]['prompt'])

        square_brief = self.brief()
        square_brief['canvas'] = {'width': 1080, 'height': 1080}
        with self.assertRaises(ValueError):
            prepare(square_brief)

        square_brief['custom_size_requested'] = True
        allowed = prepare(square_brief)
        self.assertEqual(allowed['requested_canvas'], {'width': 1080, 'height': 1080})
        self.assertIn('explicitly requested custom size', allowed['slides'][0]['prompt'])


class AnalyzerAndCatalogueTests(unittest.TestCase):
    def test_analyze_and_compare_synthetic_images(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref_path = Path(tmp) / 'ref.png'
            gen_path = Path(tmp) / 'gen.png'
            Image.new('RGB', (100, 125), (254, 254, 254)).save(ref_path)
            Image.new('RGB', (200, 250), (250, 250, 250)).save(gen_path)

            analysis = analyze_image(ref_path)
            self.assertEqual(analysis['dimensions'], [100, 125])
            self.assertEqual(analysis['aspect_ratio']['exact_ratio'], '4:5')
            self.assertEqual(analysis['luminance']['field_tone'], 'light')
            self.assertEqual(len(analysis['spatial_grid_3x3']), 9)

            diff = compare_images(ref_path, gen_path)
            self.assertTrue(diff['comparison']['aspect_ratio_match'])
            self.assertEqual(diff['comparison']['aspect_ratio_delta'], 0.0)

    def test_scaffold_and_cli_prepare_round_trip(self):
        self.assertTrue(SAMPLE_REF.is_file())
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            spec_path = tmp_dir / 'scaffold.json'
            subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / 'analyze_reference.py'),
                    str(SAMPLE_REF),
                    '--scaffold', str(spec_path),
                    '--id', 'cli-style',
                    '--name', 'CLI Style',
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            spec = json.loads(spec_path.read_text(encoding='utf-8'))
            self.assertEqual(spec['observed_evidence']['dimensions'], [622, 745])
            self.assertIn('TODO:', spec['prompt_dna'])

            # Complete all TODO fields, then run prepare_plan.py via CLI.
            spec['observed_evidence']['visual_hierarchy'] = 'Top-left headline, lower-right cutout.'
            spec['observed_evidence']['medium_and_texture'] = 'Matte white paper with crisp photo cutout.'
            spec['image_kinds'] = ['isolated object cutout']
            spec['composition'] = 'Upper-left title with diagonal lower-right object.'
            spec['typography']['headline_anatomy'] = 'Heavy geometric sans.'
            spec['typography']['supporting_copy'] = 'Light grey sans.'
            spec['palette']['text_role'] = 'Near-black ink'
            spec['palette']['accent_role'] = 'Single warm-red accent'
            spec['prompt_dna'] = 'Minimalist editorial layout with bold sans headline and cutout.'
            spec['do_not_copy'] = 'No source person, book, headline or browser arrow.'
            spec_path.write_text(json.dumps(spec, indent=2), encoding='utf-8')

            brief_path = tmp_dir / 'brief.json'
            prompts_path = tmp_dir / 'prompts.json'
            brief_path.write_text(json.dumps({
                'style_spec_path': 'scaffold.json',
                'canvas': {'width': 1080, 'height': 1350},
                'slides': [{
                    'headline': 'Clean CLI test',
                    'background': '#FEFEFE',
                    'image_description': 'Isolated studio headphones cutout.',
                }],
            }), encoding='utf-8')
            subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / 'prepare_plan.py'), str(brief_path), '--out', str(prompts_path)],
                check=True,
                capture_output=True,
                text=True,
            )
            prompts = json.loads(prompts_path.read_text(encoding='utf-8'))
            self.assertEqual(prompts['style_id'], 'cli-style')
            self.assertEqual(prompts['style_origin'], 'reverse-engineered')

    def test_promote_style_into_catalogue_and_reject_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            styles_copy = tmp_dir / 'styles.json'
            sources_copy = tmp_dir / 'sources.json'
            schema_copy = tmp_dir / 'brief-schema.json'
            styles_copy.write_text((SKILL / 'references/styles.json').read_text(encoding='utf-8'), encoding='utf-8')
            sources_copy.write_text((SKILL / 'references/sources.json').read_text(encoding='utf-8'), encoding='utf-8')
            schema_copy.write_text((SKILL / 'references/brief-schema.json').read_text(encoding='utf-8'), encoding='utf-8')

            spec_path = SKILL / 'references/examples/reverse-engineered-spec.example.json'
            entry = promote_style(spec_path, styles_path=styles_copy, sources_path=sources_copy, schema_path=schema_copy)
            self.assertEqual(entry['id'], 'example-reverse-engineered-style')

            updated_styles = json.loads(styles_copy.read_text(encoding='utf-8'))
            self.assertEqual(len(updated_styles['styles']), 8)
            updated_schema = json.loads(schema_copy.read_text(encoding='utf-8'))
            self.assertIn('example-reverse-engineered-style', updated_schema['properties']['style_id']['enum'])

            with self.assertRaises(ValueError):
                promote_style(spec_path, styles_path=styles_copy, sources_path=sources_copy, schema_path=schema_copy)


if __name__ == '__main__':
    unittest.main()
