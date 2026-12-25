# Contributing

Thanks for considering a contribution.

## Before you start

- Read the [project index](docs/PROJECT_INDEX.md) and search for an existing implementation before adding a new module.
- Keep each addition focused on a distinct learning objective or useful task.
- Do not add placeholders, cosmetic duplicates, or count-only files.
- Be clear when an example is a reusable template rather than a domain-specialized implementation. In particular, the `project-lab/` modules share 10 reusable analysis patterns across 100 subject areas; contributions should not describe these as 1,000 unique algorithms.
- Use Python 3.11 or newer and prefer the standard library.
- Never commit credentials, tokens, personal data, local environments, or generated caches.

## Project expectations

For a standalone executable project:

- Give the file a descriptive, unnumbered name.
- Add a module docstring explaining its purpose and how to run it.
- Keep logic in focused functions and provide a `main()` entry point when it is a command-line program.
- Validate input and fail with useful error messages.
- Document the expected input format and any non-obvious behavior.
- Add tests for normal cases, boundaries, and invalid input where practical.
- Avoid silently modifying or deleting user files.

For reusable modules, expose a clear function such as `run(...)` and document its input contract.

## Tests

Install the development dependencies and run the suite:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
```

Compile the project directories:

```bash
python -m compileall -q fundamentals libraries data-structures algorithms object-oriented files-and-data applications automation domain-projects project-lab
```

Before submitting, make sure both commands pass on your changes.

## Catalogue updates

When adding or removing a project:

1. Update `docs/PROJECT_INDEX.md` with its path and a truthful one-line description.
2. Update the relevant integrity test if the expected catalogue count or structure changes.
3. Check that the project can be run from a clean checkout.
4. Include the Python version and test results in your pull request.

## Pull requests

Use a concise title and explain:

- What the project teaches or solves.
- How to run it and what input it expects.
- What tests were added and which commands passed.
- Any limitations or domain assumptions.

Keep changes focused so they can be reviewed independently.
