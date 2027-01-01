from ..keys.scales import ChromaticScale
from .string import InstrumentString
from .utf8 import PluckedStringInstrument

__all__ = ['AsciiInstrument']


class AsciiInstrument(PluckedStringInstrument):
    """Render a plain text fretboard without color or Unicode symbols."""

    def render_inlays(self, frets=12, verbose=1):
        if not verbose:
            return
        width = self.fret_width()
        labels = []
        for fret, label in enumerate(self._INLAYS[:frets], 1):
            if verbose == 1 and fret not in self._INLAY_DOTS:
                label = ''
            labels.append(label.rjust(width) if verbose == 2 else label.center(width))
        print(' ' * (self.string_n_size + width) + ''.join(labels))

    def render_binding(self, frets, is_lower):
        margin = ' ' * (self.string_n_size + InstrumentString.NOTE_WIDTH)
        print(margin + '+' + ('-' * InstrumentString.NOTE_WIDTH + '+') * frets)

    def render_string(self, s, mode, frets=12, verbose=1, show_degrees=False, string_note_limit=0):
        tuning = self.strings[s - 1].tuning
        mode = mode or ChromaticScale(*tuning)
        cells = []
        for note in self.strings[s - 1].fret_notes(mode, frets, string_note_limit):
            label = ''
            if note and show_degrees:
                for degree in mode.allowed_degrees():
                    if note.same_spelling(mode[degree], ignore_octave=True):
                        label = 'R' if degree == 1 else str(degree)
                        break
            elif note:
                label = note.chr + note.alt
                if verbose:
                    label += str(note.oct)
            cells.append(label.center(InstrumentString.NOTE_WIDTH))
            if len(cells) == frets + 1:
                break
        print(str(s).rjust(self.string_n_size) + '|'.join(cells) + '|')
