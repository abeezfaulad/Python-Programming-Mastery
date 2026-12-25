# Python Programming Mastery

A practical collection of Python examples, exercises, algorithms, and small applications. I built this repository to keep a wide range of learning material in one place, from basic programming concepts to more involved projects.

The best way to use it is to pick a topic, read the code, run it, change it, and try to understand why it works.

## What's included

- **Fundamentals** — syntax, variables, control flow, functions, and modules.
- **Data structures** — common structures and their operations.
- **Algorithms** — searching, sorting, recursion, and problem-solving.
- **Object-oriented programming** — classes, composition, and related patterns.
- **Libraries** — focused examples of reusable Python functionality.
- **Files and data** — working with files, CSV, JSON, and related formats.
- **Automation** — scripts for practical, repeatable tasks.
- **Applications and domain projects** — small programs based on practical use cases.
- **Project lab** — 1,000 standalone examples arranged across 100 subject areas.
- **Tests and documentation** — the test suite and project index.

The repository currently tracks **2,491 implemented Python files/modules** across its collections. This is a repository inventory count, not a claim that every entry is a large or production-ready application. Some areas contain focused exercises or small utilities.

## Getting started

You need Python 3.11 or newer.

Clone the repository:

```bash
git clone https://github.com/abeezfaulad/Python-Programming-Mastery.git
cd Python-Programming-Mastery
```

Run an individual example:

```bash
python fundamentals/temperature_converter.py
```

Install the development tools and run the tests:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

On Windows, activate the environment with `.venv\\Scripts\\activate`.

Not every file is intended to be run in exactly the same way. Check the individual file or its surrounding folder when an example has specific input or setup requirements.

## Finding your way around

| Directory | Purpose |
|---|---|
| `fundamentals/` | Core language concepts |
| `libraries/` | Reusable examples and utilities |
| `data-structures/` | Data structure implementations |
| `algorithms/` | Algorithm examples |
| `object-oriented/` | Object-oriented programming |
| `files-and-data/` | File and data handling |
| `automation/` | Automation scripts |
| `applications/` | Practical applications |
| `domain-projects/` and `domain_projects/` | Domain-focused examples |
| `project-lab/` | Grouped standalone project examples |
| `tests/` | Automated tests |
| `docs/` | Project index and documentation |

Start with [the project index](docs/PROJECT_INDEX.md) to browse the collection.

## Contributing

Suggestions, bug reports, and improvements are welcome. Before opening a pull request, please:

1. Explain what the change adds or fixes.
2. Keep examples focused and readable.
3. Include input validation where it makes sense.
4. Add or update tests for changed behavior.
5. Avoid adding placeholders or near-duplicate examples.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution guidelines.

## Project status

This is an ongoing personal project. The collection is broad, but its examples are not all equally mature or equally tested. Automated tests help catch regressions; they do not guarantee that every program is suitable for production use. If you find an issue, please open one with the file path and steps to reproduce it.

## License

Released under the [MIT License](LICENSE).
