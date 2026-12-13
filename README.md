# Synthetix

**Synthetix**: Deterministic synthetic mock data generator and template-driven fixture factory for Python 3.12.

Synthetix is a lightweight, zero-dependency library designed for developers to rapidly generate rich mock data, fixtures, and structural test datasets using declarative templates and deterministic pseudo-random seeding.

## Features

- **Template-driven Generation**: Define schemas and templates to produce nested dictionaries, lists, and scalar values.
- **Deterministic Seeding**: Fully reproducible outputs using built-in pseudo-random generators.
- **Zero External Dependencies**: Built entirely using Python 3.12 standard library modules.
- **Built-in Type Generators**: Support for names, emails, UUIDs, dates, numbers, custom choices, and weighted distributions.

## Installation & Testing

Run unit tests using the standard library unittest discover command:

```bash
python -m unittest discover -v
```
