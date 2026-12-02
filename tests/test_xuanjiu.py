import unittest
from scripts.generate_xuanjiu import make_groups

class TestXuanjiu(unittest.TestCase):
    def test_groups_are_nine_unique_numbers(self):
        class D:
            def __init__(self, nums): self.numbers = set(nums)
        history = [D(range(1,21)) for _ in range(120)]
        cfg = {"windows":[30,100,300],
               "weights":{"short_frequency":0.45,"medium_frequency":0.35,"long_frequency":0.20}}
        groups, _ = make_groups(history, 5, cfg, 123)
        self.assertEqual(len(groups), 5)
        for g in groups:
            self.assertEqual(len(g), 9)
            self.assertEqual(len(set(g)), 9)
            self.assertTrue(all(1 <= n <= 80 for n in g))

if __name__ == "__main__": unittest.main()
