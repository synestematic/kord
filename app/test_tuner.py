import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from app import tuner
from kord.instruments import PluckedStringInstrument


class TuningTest(unittest.TestCase):

    def setUp(self):
        self.directory = Path(self.enterContext(TemporaryDirectory()))
        self.enterContext(patch.object(tuner, 'TUNINGS_DIR', self.directory))

    def testTuningSymbols(self):
        symbols = ['E4', 'Bb3', 'F#1']
        (self.directory / 'guitar.yaml').write_text('custom: [E4, Bb3, F#1]  # tuning')
        notes = tuner.load_tuning_data()['guitar']['custom']

        expected = [('E', '', 4), ('B', 'b', 3), ('F', '#', 1)]
        self.assertEqual([tuple(note) for note in notes], expected)
        for tuning in (notes, symbols):
            instrument = PluckedStringInstrument(*tuning)
            self.assertEqual([tuple(s.tuning) for s in instrument.strings], expected)

    def testSkipInvalidTuning(self):
        (self.directory / 'bass.yaml').write_text('bad: [E4, H3]\ngood: [G2]')
        with patch('builtins.print') as warning:
            result = tuner.load_tuning_data()
        self.assertEqual(list(result['bass']), ['good'])
        warning.assert_called_once()

    def testSkipInvalidYaml(self):
        (self.directory / 'broken.yaml').write_text('standard: [A3')
        (self.directory / 'ukulele.yaml').write_text('lowG: [A3, E3, C3, G2]')
        with patch('builtins.print') as warning:
            result = tuner.load_tuning_data()
        self.assertEqual(list(result), ['ukulele'])
        warning.assert_called_once()
