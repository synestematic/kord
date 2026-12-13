import unittest

from .chords import (
    PowerChord,
    Suspended4Chord, Suspended2Chord,
    MajorTriad, MinorTriad, AugmentedTriad, DiminishedTriad,
    MajorSixthChord, MinorSixthChord,
    MajorSeventhChord, MinorSeventhChord, DominantSeventhChord,
    DiminishedSeventhChord, HalfDiminishedSeventhChord,
    MajorAdd9Chord, MinorAdd9Chord, AugmentedAdd9Chord, DiminishedAdd9Chord,
    MajorNinthChord, MinorNinthChord,
    DominantNinthChord, DominantMinorNinthChord,
)

from ..notes.constants import (
    A_0, A_1, A_2, B_0, B_1, C_0, C_1, C_2, C_3, D_0, D_1, E_0, E_1, F_0, F_1, G_0, G_1,
    E_FLAT_0, E_FLAT_1, B_FLAT_0, B_FLAT_1, G_FLAT_0, G_FLAT_1, D_FLAT_0, D_FLAT_1,
    G_SHARP_0, G_SHARP_1,
    B_DOUBLE_FLAT_0, B_DOUBLE_FLAT_1,
)

__all__ = [
    'ChordTest',
]


class ChordTest(unittest.TestCase):

    def testPowerChord(self):
        chord = PowerChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert not chord[3] , chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert not chord[10] , chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testSuspended4Chord(self):
        chord = Suspended4Chord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert not chord[3] , chord[3]
        assert chord[4].same_spelling(F_0, ignore_octave=False), chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert not chord[10] , chord[10]
        assert chord[11].same_spelling(F_1, ignore_octave=False), chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testSuspended2Chord(self):
        chord = Suspended2Chord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert not chord[3] , chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert not chord[10] , chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMajorTriad(self):
        chord = MajorTriad(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMinorTriad(self):
        chord = MinorTriad(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testAugmentedTriad(self):
        chord = AugmentedTriad(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_SHARP_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_SHARP_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testDiminishedTriad(self):
        chord = DiminishedTriad(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_FLAT_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_FLAT_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMajorSixthChordChord(self):
        chord = MajorSixthChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert chord[6].same_spelling(A_0, ignore_octave=False), chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert chord[13].same_spelling(A_1, ignore_octave=False), chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMinorSixthChord(self):
        chord = MinorSixthChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert chord[6].same_spelling(A_0, ignore_octave=False), chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert chord[13].same_spelling(A_1, ignore_octave=False), chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMajorSeventhChord(self):
        chord = MajorSeventhChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMinorSeventhChord(self):
        chord = MinorSeventhChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testDominantSeventhChord(self):
        chord = DominantSeventhChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testHalfDiminishedSeventhChord(self):
        chord = HalfDiminishedSeventhChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_FLAT_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_FLAT_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testDiminishedSeventhChord(self):
        chord = DiminishedSeventhChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert not chord[2] , chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_FLAT_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_DOUBLE_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert not chord[9] , chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_FLAT_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_DOUBLE_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMajorAdd9Chord(self):
        chord = MajorAdd9Chord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMinorAdd9Chord(self):
        chord = MinorAdd9Chord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testAugmentedAdd9Chord(self):
        chord = AugmentedAdd9Chord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_SHARP_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_SHARP_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testDiminishedAdd9Chord(self):
        chord = DiminishedAdd9Chord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_FLAT_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert not chord[7] , chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_FLAT_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert not chord[14] , chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMajorNinthChord(self):
        chord = MajorNinthChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testMinorNinthChord(self):
        chord = MinorNinthChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_FLAT_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_FLAT_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testDominantNinthChord(self):
        chord = DominantNinthChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]


    def testDominantMinorNinthChord(self):
        chord = DominantMinorNinthChord(*C_3)
        assert not chord[0] , chord[0]
        assert chord[1].same_spelling(C_0, ignore_octave=False), chord[1]
        assert chord[2].same_spelling(D_FLAT_0, ignore_octave=False), chord[2]
        assert chord[3].same_spelling(E_0, ignore_octave=False), chord[3]
        assert not chord[4] , chord[4]
        assert chord[5].same_spelling(G_0, ignore_octave=False), chord[5]
        assert not chord[6] , chord[6]
        assert chord[7].same_spelling(B_FLAT_0, ignore_octave=False), chord[7]
        assert chord[8].same_spelling(C_1, ignore_octave=False), chord[8]
        assert chord[9].same_spelling(D_FLAT_1, ignore_octave=False), chord[9]
        assert chord[10].same_spelling(E_1, ignore_octave=False), chord[10]
        assert not chord[11] , chord[11]
        assert chord[12].same_spelling(G_1, ignore_octave=False), chord[12]
        assert not chord[13] , chord[13]
        assert chord[14].same_spelling(B_FLAT_1, ignore_octave=False), chord[14]
        assert chord[15].same_spelling(C_2, ignore_octave=False), chord[15]
