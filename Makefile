.PHONY: validate test catalog check

validate:
	python tools/validate_suite.py

test:
	python -m unittest discover -s tests -v

catalog:
	python tools/build_catalog.py --output dist/skills-catalog.json

check: validate test
