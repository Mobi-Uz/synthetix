from typing import Any, Dict, List
from synthetix.generator import Generator

class TemplateEngine:
    """Engine to evaluate dictionaries and lists containing generator directives."""
    
    def __init__(self, generator: Generator):
        self.generator = generator

    def evaluate(self, template: Any) -> Any:
        """Recursively evaluate a template structure and replace directives with data."""
        if isinstance(template, dict):
            # Check if it's a command directive dict like {"$type": "integer", "min": 1, "max": 10}
            if "$type" in template:
                return self._evaluate_directive(template)
            return {k: self.evaluate(v) for k, v in template.items()}
        elif isinstance(template, list):
            return [self.evaluate(item) for item in template]
        else:
            return template

    def _evaluate_directive(self, directive: Dict[str, Any]) -> Any:
        dtype = directive["$type"]
        if dtype == "integer":
            return self.generator.integer(
                directive.get("min", 0),
                directive.get("max", 100)
            )
        elif dtype == "float":
            return self.generator.float_num(
                directive.get("min", 0.0),
                directive.get("max", 100.0)
            )
        elif dtype == "boolean":
            return self.generator.boolean(directive.get("probability", 0.5))
        elif dtype == "choice":
            return self.generator.choice(directive.get("items", []))
        elif dtype == "uuid":
            return self.generator.uuid_str()
        elif dtype == "email":
            return self.generator.email(directive.get("domain"))
        elif dtype == "date":
            return self.generator.date_iso(
                directive.get("start_year", 2020),
                directive.get("end_year", 2026)
            )
        elif dtype == "custom":
            return self.generator.custom(directive.get("name", ""))
        elif dtype == "list":
            count = directive.get("count", 3)
            item_template = directive.get("items", None)
            if item_template is None:
                return [None] * count
            return [self.evaluate(item_template) for _ in range(count)]
        else:
            raise ValueError(f"Unknown directive type: {dtype}")
