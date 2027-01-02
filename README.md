# JSON Diff CLI

A dependency-free Python command-line utility for inspecting changes between JSON files.

## Run

Requires Python 3.9 or newer. From the repository directory run

```bash
python -m jsondiff examples/before.json examples/after.json
python -m unittest discover -s tests
```

Exit codes are 0 for equal documents, 1 for differences, and 2 for input errors.
Paths use JSON Pointer escaping. Array comparisons are positional. Output is a
human-readable change report and is not guaranteed to be an executable JSON Patch.
Duplicate object keys and non-finite numeric literals are rejected.

## Install locally

```bash
python -m pip install .
json-diff-cli examples/before.json examples/after.json
```

The command exits with status 1 when differences are found.

## Contributing

Run the tests and include a minimal example when reporting a bug. Contributions
should include tests for changed behavior.

## License

MIT. See LICENSE.
