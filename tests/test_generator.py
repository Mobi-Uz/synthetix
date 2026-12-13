import unittest
from synthetix.generator import Generator

class TestGenerator(unittest.TestCase):
    def test_determinism(self):
        g1 = Generator(seed=42)
        g2 = Generator(seed=42)
        self.assertEqual(g1.integer(1, 1000), g2.integer(1, 1000))
        self.assertEqual(g1.email(), g2.email())
        self.assertEqual(g1.uuid_str(), g2.uuid_str())

    def test_integer_bounds(self):
        g = Generator(seed=123)
        for _ in range(50):
            val = g.integer(10, 20)
            self.assertTrue(10 <= val <= 20)

    def test_float_bounds(self):
        g = Generator(seed=123)
        for _ in range(50):
            val = g.float_num(5.0, 10.0)
            self.assertTrue(5.0 <= val <= 10.0)

    def test_choice(self):
        g = Generator(seed=1)
        items = ["a", "b", "c"]
        res = g.choice(items)
        self.assertIn(res, items)
        with self.assertRaises(ValueError):
            g.choice([])

    def test_custom_provider(self):
        g = Generator(seed=1)
        g.register_provider("constant_token", lambda: "secret_token_123")
        self.assertEqual(g.custom("constant_token"), "secret_token_123")
        with self.assertRaises(KeyError):
            g.custom("non_existent")

if __name__ == "__main覚えて__":
    unittest.main()
