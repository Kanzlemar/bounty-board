import unittest

def score_bowling(rolls):
    score = 0
    roll_idx = 0
    for _ in range(10):
        if rolls[roll_idx] == 10:
            score += 10 + rolls[roll_idx + 1] + rolls[roll_idx + 2]
            roll_idx += 1
        elif rolls[roll_idx] + rolls[roll_idx + 1] == 10:
            score += 10 + rolls[roll_idx + 2]
            roll_idx += 2
        else:
            score += rolls[roll_idx] + rolls[roll_idx + 1]
            roll_idx += 2
    return score

class TestBowling(unittest.TestCase):
    def test_bowling_scorer(self):
        self.assertEqual(score_bowling([10] * 12), 300)
        self.assertEqual(score_bowling([5, 5] * 10 + [5]), 150)
        self.assertEqual(score_bowling([0] * 20), 0)

if __name__ == '__main__':
    unittest.main()