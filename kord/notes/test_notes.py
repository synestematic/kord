import unittest

from . import NotePitch

from .constants import (
    F_4, B_4, B_5,
    C_FLAT_3, C_FLAT_4, D_FLAT_4, B_FLAT_4, E_FLAT_5, D_FLAT_3, 
    E_SHARP_3, B_SHARP_3, D_SHARP_4, C_SHARP_5, C_SHARP_3,
    D_DOUBLE_FLAT_4,
)

from ..errors import InvalidNote, InvalidAlteration, InvalidOctave

__all__ = [
    'TestInvalidNotes',
    'NoteEqualityTest',
]


class TestInvalidNotes(unittest.TestCase):

    def testInvalidChars(self):
        with self.assertRaises(InvalidNote):
            NotePitch('Y')
 
    def testInvalidAlteration(self):
        with self.assertRaises(InvalidAlteration):
            NotePitch('C', '###')
        with self.assertRaises(InvalidAlteration):
            NotePitch('C', [])
        with self.assertRaises(InvalidAlteration):
            NotePitch('C', 'bbb', 5)

    def testInvalidOctaveType(self):
        with self.assertRaises(InvalidOctave):
            NotePitch('C', '#', '4')
        with self.assertRaises(InvalidOctave):
            NotePitch('C', '#', None)
        with self.assertRaises(InvalidOctave):
            NotePitch('C', '#', True)
        with self.assertRaises(InvalidOctave):
            NotePitch('C', '#', 4.5)

    def testMaxOctave(self):
        with self.assertRaises(InvalidOctave):
            NotePitch('C', NotePitch.MAXIMUM_OCTAVE + 1)

    def testMinOctave(self):
        with self.assertRaises(InvalidOctave):
            NotePitch('F', -1)


class NoteEqualityTest(unittest.TestCase):

    DANGEROUS_NON_EQUALS = (
        # ''' Used mainly to test B#, Cb, etc... '''

        (C_FLAT_3, B_SHARP_3),
        (E_FLAT_5, D_SHARP_4),

        (B_5, C_FLAT_4),

        (E_SHARP_3, F_4),


        (NotePitch('B', 'b'), NotePitch('C', 'bb')),
        (NotePitch('A', '#'), NotePitch('C', 'bb')),

        (NotePitch('B'     ), NotePitch('C', 'b')),
        (NotePitch('A', '##'), NotePitch('C', 'b')),

        (NotePitch('B', '#'), NotePitch('C', '')),
        (NotePitch('B', '#'), NotePitch('D', 'bb')),

        (NotePitch('B', '##'), NotePitch('C', '#')),
        (NotePitch('B', '##'), NotePitch('D', 'b')),


        # these should eval False OK
        (NotePitch('A', '#'), B_FLAT_4),
        (NotePitch('A', '##'), B_4),
        (NotePitch('C', ''), D_DOUBLE_FLAT_4),
        (NotePitch('C', '#'), D_FLAT_4),
    )

    def setUp(self):
        print()

    def testNotEnharmonic(self):
        for note_pair in self.DANGEROUS_NON_EQUALS:
            assert not note_pair[0].same_spelling(note_pair[1], ignore_octave=False), (note_pair[0], note_pair[1])
            assert note_pair[0] - note_pair[1] != 0, (note_pair[0], note_pair[1])


    def testAreEnharmonic(self):
        ''' checks note_pairs in enharmonic rows for different types of enharmonic equality '''
        for note_pair in NotePitch.EnharmonicMatrix():

            # PASS ENHARMONIC EQUALITY
            assert note_pair[0] == note_pair[1], (note_pair[0], note_pair[1])

            # DO NOT PASS NOTE EQUALITY
            assert not note_pair[0].same_spelling(note_pair[1], ignore_octave=False), (note_pair[0], note_pair[1])
            assert not note_pair[0].same_spelling(note_pair[1], ignore_octave=True), (note_pair[0], note_pair[1])

            # CHECK DELTA_ST == 0
            assert not note_pair[0] < note_pair[1], (note_pair[0], note_pair[1])
            assert not note_pair[0] > note_pair[1], (note_pair[0], note_pair[1])
            assert note_pair[0] <= note_pair[1], (note_pair[0], note_pair[1])
            assert note_pair[0] >= note_pair[1], (note_pair[0], note_pair[1])
            assert note_pair[0] - note_pair[1] == 0, (note_pair[0], note_pair[1])


    def testSameSpelling(self):
        self.assertFalse(C_SHARP_3.same_spelling(C_SHARP_5))
        self.assertTrue(C_SHARP_3.same_spelling(C_SHARP_5, ignore_octave=True))
        self.assertFalse(C_SHARP_3.same_spelling(C_SHARP_5, ignore_octave=False))
        self.assertTrue(C_SHARP_3.same_spelling(NotePitch('C', '#', 3), ignore_octave=False))
        self.assertFalse(C_SHARP_3.same_spelling(D_FLAT_3, ignore_octave=True))
        self.assertFalse(C_SHARP_3.same_spelling(NotePitch('C', 3), ignore_octave=True))
