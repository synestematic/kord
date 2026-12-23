import os
from pathlib import Path
import subprocess
import sys
import unittest


class FretboardTest(unittest.TestCase):

    def render(self, *args):
        root = Path(__file__).resolve().parents[1]
        return subprocess.check_output(
            [sys.executable, str(root / 'app/fretboard.py'), *args, '-f', '5'],
            env={**os.environ, 'PYTHONPATH': str(root), 'PYTHONIOENCODING': 'utf-8'},
            encoding='utf-8',
        )

    def testAsciiNotes(self):
        for root, scale, note in [('G#', 'major', 'F##4'), ('Cb', 'minor', 'Abb4')]:
            with self.subTest(root=root):
                output = self.render(root, '-s', scale, '--ascii')
                self.assertTrue(output.isascii())
                self.assertNotIn('\x1b', output)
                self.assertIn(note, output)
                self.assertIn(f'{root} {scale} scale', output)
                for line in output.splitlines():
                    if '|' in line or '+' in line:
                        self.assertEqual(len(line), 37)

    def testAsciiDegrees(self):
        output = self.render('C', '--degrees', '--ascii')
        self.assertTrue(output.isascii())
        self.assertIn(' R ', output)
        self.assertIn(' 3 ', output)

    def testUnicodeDefault(self):
        self.assertIn('𝄪', self.render('G#', '-s', 'major'))
