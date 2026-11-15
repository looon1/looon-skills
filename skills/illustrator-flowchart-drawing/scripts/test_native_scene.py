import json
from pathlib import Path
import tempfile
import unittest

from prepare_native_scene import normalize, prepare


class NativeParagraphTests(unittest.TestCase):
    def scene(self):
        return {'width': 500, 'height': 250, 'labels': [
            {'name': 'paragraph', 'text': 'Included\r\nH2O2', 'bounds': [20,20,400,150],
             'size': 24, 'bold_lines': [0], 'runs': [
                 {'start': 10, 'end': 11, 'size': 16.8, 'baseline_shift': -5},
                 {'start': 12, 'end': 13, 'size': 16.8, 'baseline_shift': -5}]}]}

    def test_complete_paragraph_and_live_subscripts(self):
        source = self.scene()
        cfg = normalize(source)
        self.assertEqual(source['labels'][0]['text'], 'Included\r\nH2O2')
        t = cfg['labels'][0]
        self.assertEqual(t['text'], 'Included\nH2O2')
        self.assertEqual(len(t['styles']), len(t['text']))
        self.assertEqual(t['styles'][0], ['Arial-BoldMT', 24, 0])
        self.assertEqual(t['styles'][9], ['ArialMT', 24, 0])
        self.assertEqual(t['styles'][10], ['ArialMT', 16.8, -5])
        self.assertEqual(t['styles'][12], ['ArialMT', 16.8, -5])

    def test_invalid_run_and_duplicate_name_rejected(self):
        d = self.scene(); d['labels'][0]['runs'][0]['end'] = 40
        with self.assertRaisesRegex(ValueError, 'outside'): normalize(d)
        d = self.scene(); d['labels'].append(dict(d['labels'][0]))
        with self.assertRaisesRegex(ValueError, 'unique'): normalize(d)

    def test_run_overlap_and_astral_offset_rejected(self):
        d = self.scene(); d['labels'][0]['runs'].append({'start':10,'end':12})
        with self.assertRaisesRegex(ValueError, 'overlap'): normalize(d)
        d = self.scene(); d['labels'][0]['text'] += '\U0001f9ec'
        with self.assertRaisesRegex(ValueError, 'UTF-16'): normalize(d)

    def test_invalid_geometry_rejected(self):
        d = self.scene(); d['elements']=[{'name':'edge','type':'path','points':[[[30,20]],[[30,20]]], 'arrow':[7,6]}]
        with self.assertRaisesRegex(ValueError, 'nonzero'): normalize(d)
        d = self.scene(); d['labels'][0]['bounds'][2] = 501
        with self.assertRaisesRegex(ValueError, 'artboard'): normalize(d)
        d = self.scene(); d['width'] = float('nan')
        with self.assertRaisesRegex(ValueError, 'finite'): normalize(d)

    def test_prepare_is_portable_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp); manifest = base/'scene.json'
            manifest.write_text(json.dumps(self.scene()))
            cfg = prepare(manifest, base/'job', base/'output')
            self.assertEqual(cfg['output'], str((base/'output').resolve()))
            self.assertTrue((base/'job/compose.jsx').is_file())
            self.assertTrue((base/'job/verify.jsx').is_file())
            with self.assertRaisesRegex(ValueError, 'fresh'): prepare(manifest, base/'job', base/'output')


if __name__ == '__main__': unittest.main()
