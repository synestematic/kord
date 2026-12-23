"""Load instrument tunings from YAML files for the fretboard application."""

from pathlib import Path

import yaml

from kord.errors import InvalidNote, InvalidAlteration, InvalidOctave
from kord.parsers.pitch_parser import NotePitchParser

TUNINGS_DIR = Path(__file__).resolve().parent / 'tunings'


def load_tuning_data():
    data = {}
    for path in sorted(TUNINGS_DIR.glob('*.yaml')):
        try:
            instrument_data = yaml.safe_load(path.read_text(encoding='utf-8'))
        except (OSError, UnicodeError, yaml.YAMLError) as error:
            print(f'WARNING: Cannot load {path.name}, ignoring file... {error}')
            continue

        if not isinstance(instrument_data, dict) or not instrument_data:
            print(f'WARNING: Expected a mapping of tunings in {path.name}, ignoring file...')
            continue

        tunings = {}
        for tuning, symbols in instrument_data.items():
            if not isinstance(tuning, str) or not isinstance(symbols, list) or not symbols:
                print(f'WARNING: Invalid tuning "{tuning}" in {path.name}, ignoring tuning...')
                continue

            notes = []
            for symbol in symbols:
                try:
                    notes.append(NotePitchParser(symbol).parse())
                except (InvalidNote, InvalidAlteration, InvalidOctave):
                    print(
                        f'WARNING: "{symbol}" is not a valid note, '
                        f'ignoring {path.name} "{tuning}" tuning...'
                    )
                    break
            else:
                tunings[tuning] = notes

        data[path.stem] = tunings

    return data
