import unittest
from unittest.mock import patch

from app import tuner
from kord.instruments import PluckedStringInstrument


class TuningTest(unittest.TestCase):

    def testTuningSymbols(self):
        symbols = ['E4', 'Bb3', 'F#1']
        with patch.object(tuner, 'json_instruments', return_value=['guitar']), \
             patch.object(tuner, 'open_instrument', return_value={'custom': symbols}):
            notes = tuner.load_tuning_data()['guitar']['custom']

        expected = [('E', '', 4), ('B', 'b', 3), ('F', '#', 1)]
        self.assertEqual([tuple(note) for note in notes], expected)
        for tuning in (notes, symbols):
            instrument = PluckedStringInstrument(*tuning)
            self.assertEqual([tuple(s.tuning) for s in instrument.strings], expected)

    def testSkipInvalidTuning(self):
        tunings = {'bad': ['E4', 'H3'], 'good': ['G2']}
        with patch.object(tuner, 'json_instruments', return_value=['bass']), \
             patch.object(tuner, 'open_instrument', return_value=tunings), \
             patch('builtins.print') as warning:
            result = tuner.load_tuning_data()
        self.assertEqual(list(result['bass']), ['good'])
        warning.assert_called_once()
