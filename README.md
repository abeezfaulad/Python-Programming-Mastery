# Python Programming Mastery

A structured, continuously expanding collection of Python exercises, utilities, algorithms, and small applications. The aim is practical learning through readable code, runnable examples, and automated checks.

[![Python quality checks](https://github.com/abeezfaulad/Python-Programming-Mastery/actions/workflows/python.yml/badge.svg?branch=main)](https://github.com/abeezfaulad/Python-Programming-Mastery/actions/workflows/python.yml)

## Current catalogue

- **2,491 indexed Python modules** in the project catalogue.
- **Python support:** 3.11 and newer.
- **Dependencies:** standard library for the projects; pytest is used for development tests.
- **Project lab:** 1,000 domain-labelled examples across 100 subject areas, built from 10 reusable analysis patterns.
- **Domain projects:** 500 record-processing utilities across 25 domains.

### A note on the project count

The catalogue is intentionally broad. The 1,000 modules in `project-lab/` apply the same 10 analysis patterns (such as metric profiling, threshold checks, validation, trend summaries, and dependency ordering) to 100 subject areas. They are independently runnable, domain-labelled learning templates; they are **not** 1,000 wholly different algorithms or fully specialized production applications. The smaller algorithms, fundamentals, library, and application sections contain more individually tailored implementations.

The count measures indexed runnable modules, not 2,491 unique algorithms. Please use the project index to inspect the actual scope before relying on a module for real-world work.

## Repository layout

- `fundamentals/` — Python syntax, control flow, functions, and modules
- `libraries/` — reusable calculations and utilities
- `data-structures/` — practical data-structure implementations
- `algorithms/` — searching, sorting, graph, and optimization exercises
- `object-oriented/` — classes, composition, and design patterns
- `files-and-data/` — file formats, data processing, and persistence
- `automation/` — safe workflow and command-line utilities
- `applications/` — small practical applications
- `domain-projects/` — domain-oriented record-processing examples
- `project-lab/` — domain-labelled analysis templates
- `tests/` — automated smoke and behavior checks
- `docs/PROJECT_INDEX.md` — complete numbered catalogue

## Quick start

Requires Python 3.11 or newer.

Run an individual script:

```bash
python fundamentals/temperature_converter.py
```

Run the automated test suite:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
```

Many data-oriented modules read JSON from standard input. For example:

```bash
echo '{"values": [12, 18, 21]}' | python project-lab/statistics/metric_profile.py
```

Check each module's docstring and `run(...)` signature for its exact input schema.

## Quality checks

GitHub Actions checks Python 3.11–3.14 by installing pytest, running the test suite, and compiling the project directories. The tests include import and basic behavior checks for the 500 `domain-projects/` modules and the 1,000 `project-lab/` modules. These checks are useful safeguards, but they do not replace deeper domain validation or review of every possible input.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for project standards. Please report bugs with the module path, Python version, input, and observed output.

## Project index

Browse [the complete project index](docs/PROJECT_INDEX.md) before choosing a module.
