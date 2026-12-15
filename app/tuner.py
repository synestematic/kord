"""
this module is in charge of loading the data of the .json files in the tunings directory and make it available to the fretboard application.
"""

import os
import json

from kord.errors import InvalidNote, InvalidAlteration, InvalidOctave
from kord.parsers.pitch_parser import NotePitchParser

JSON_DIR = '{}/tunings'.format( os.path.dirname(os.path.realpath(__file__)) )

def json_instruments():
    return [
        f.split('.')[0] for f in os.listdir(JSON_DIR) if f.endswith('.json')
    ]

def open_instrument(instrument):
    try:
        with open('{}/{}.json'.format(JSON_DIR, instrument)) as js:
            return json.load(js)
    except:
        return {}

def load_tuning_data():
    data = {}
    for instrument in json_instruments():

        instrument_data = open_instrument(instrument)
        if not instrument_data:
            print('WARNING: {}.json is not valid json, ignoring file...'.format(instrument))
            continue

        tunings = {}
        for tuning, symbols in instrument_data.items():
            notes = []
            for symbol in symbols:
                try:
                    notes.append(NotePitchParser(symbol).parse())
                except (InvalidNote, InvalidAlteration, InvalidOctave):
                    print(
                        f'WARNING: "{symbol}" is not a valid note, '
                        f'ignoring {instrument}.json "{tuning}" tuning...'
                    )
                    break
            else:
                tunings[tuning] = notes

        data[instrument] = tunings

    return data
