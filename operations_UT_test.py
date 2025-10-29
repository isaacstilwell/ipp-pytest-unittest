import unittest

class Fail(unittest.TestCase):
    def test_fail(self):
        self.assertEqual(1, 1)