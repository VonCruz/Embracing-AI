import unittest
from embracing.engine import Profile, overlap, match, rank
from embracing.server import PROFILES

class MatchingTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(overlap([' Python ', 'python'], ['PYTHON']), 1)
    def test_empty(self):
        self.assertEqual(overlap([], []), 0)
    def test_rank(self):
        self.assertEqual([r['id'] for r in rank(PROFILES[0], PROFILES)], ['p2','p3','p4'])
    def test_explanation(self):
        r = match(PROFILES[0], PROFILES[1])
        self.assertEqual(r['shared_goals'], ['climate tech','prototype'])
        self.assertAlmostEqual(r['score'], .8667)
    def test_ties(self):
        a = Profile('a','A',(),(),())
        b = Profile('b','B',(),(),())
        c = Profile('c','C',(),(),())
        self.assertEqual([r['id'] for r in rank(a,[c,b,a])], ['b','c'])
