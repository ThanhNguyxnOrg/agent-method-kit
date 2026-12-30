# Continuous integration

The pull-request workflow runs the repository's standard-library checks on Python 3.12:

1. `python tools/validate_suite.py`
2. `python -m unittest discover -s tests -v`

A green CI run proves only that the deterministic repository checks passed for that commit. It does not prove that every skill improves model behavior or that all agent runtimes are compatible. Those questions require the experiments in [evaluation.md](evaluation.md).

The workflow uses read-only repository permissions. Runtime-specific compatibility testing is intentionally not performed by the default CI job.
