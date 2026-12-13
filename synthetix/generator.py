import random
import uuid
import datetime
from typing import Any, Callable, Dict, List, Optional

class Generator:
    """Deterministic synthetic mock data generator."""
    
    def __init__(self, seed: Optional[int] = None):
        self._rng = random.Random(seed)
        self._custom_providers: Dict[str, Callable[[], Any]] = {}

    def seed(self, value: int) -> None:
        """Reset the internal RNG seed."""
        self._rng.seed(value)

    def register_provider(self, name: str, provider: Callable[[], Any]) -> None:
        """Register a custom data provider function."""
        self._custom_providers[name] = provider

    def integer(self, min_val: int = 0, max_val: int = 100) -> int:
        """Generate a random integer within range."""
        return self._rng.randint(min_val, max_val)

    def float_num(self, min_val: float = 0.0, max_val: float = 100.0) -> float:
        """Generate a random float within range."""
        return self._rng.uniform(min_val, max_val)

    def boolean(self, true_probability: float = 0.5) -> bool:
        """Generate a boolean value with a given probability of being True."""
        return self._rng.random() < true_probability

    def choice(self, items: List[Any]) -> Any:
        """Pick a random item from a list."""
        if not items:
            raise ValueError("Cannot choose from an empty list")
        return self._rng.choice(items)

    def choices(self, items: List[Any], k: int = 1) -> List[Any]:
        """Pick k random items from a list with replacement."""
        if not items:
            raise ValueError("Cannot choose from an empty list")
        return self._rng.choices(items, k=k)

    def uuid_str(self) -> str:
        """Generate a random UUID string using the RNG."""
        # Using random bytes seeded by self._rng for reproducibility
        b = bytearray(self._rng.getrandbits(8) for _ in range(16))
        return str(uuid.UUID(bytes=bytes(b), version=4))

    def email(self, domain: Optional[str] = None) -> str:
        """Generate a random synthetic email address."""
        domains = [domain] if domain else ["example.com", "test.org", "synthetix.dev", "mockdata.net"]
        first_names = ["alex", "jordan", "taylor", "morgan", "casey", "riley", "sam", "chris"]
        last_names = ["smith", "jones", "brown", "wilson", "moore", "taylor", "anderson"]
        f = self._rng.choice(first_names)
        l = self._rng.choice(last_names)
        d = self._rng.choice(domains)
        num = self._rng.randint(10, 999)
        return f"{f}.{l}{num}@{d}"

    def date_iso(self, start_year: int = 2020, end_year: int = 2026) -> str:
        """Generate a random ISO date string."""
        start_date = datetime.date(start_year, 1, 1)
        end_date = datetime.date(end_year, 12, 31)
        delta = (end_date - start_date).days
        random_days = self._rng.randint(0, max(0, delta))
        result_date = start_date + datetime.timedelta(days=random_days)
        return result_date.isoformat()

    def custom(self, name: str) -> Any:
        """Invoke a registered custom provider."""
        if name not in self._custom_providers:
            raise KeyError(f"Custom provider '{name}' not registered.")
        return self._custom_providers[name]()
