import unittest
from synthetix.generator import Generator
from synthetix.template import TemplateEngine

class TestTemplateEngine(unittest.TestCase):
    def test_template_evaluation(self):
        generator = Generator(seed=99)
        engine = TemplateEngine(generator)
        
        template = {
            "id": {"$type": "uuid"},
            "score": {"$type": "integer", "min": 50, "max": 100},
            "active": {"$type": "boolean", "probability": 1.0},
            "tags": {"$type": "list", "count": 2, "items": {"$type": "choice", "items": ["alpha", "beta"]}},
            "static_field": "unchanged"
        }

        result = engine.evaluate(template)
        
        self.assertIsInstance(result["id"], str)
        self.assertTrue(50 <= result["score"] <= 100)
        self.assertTrue(result["active"])
        self.assertEqual(len(result["tags"]), 2)
        self.assertEqual(result["static_field"], "unchanged")

    def test_invalid_directive(self):
        generator = Generator(seed=1)
        engine = TemplateEngine(generator)
        with self.assertRaises(ValueError):
            engine.evaluate({"$type": "unknown_directive_xyz"})

if __name__ == "__main__":
    unittest.main()
