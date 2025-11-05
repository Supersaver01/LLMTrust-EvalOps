install:
	python -m pip install -e .

test:
	python -m unittest discover -s tests -v

scan:
	python -m llmtrust_evalops scan --input examples/sample_assets.json --output reports/latest.json

lint:
	ruff check .
