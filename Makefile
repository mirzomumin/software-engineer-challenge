.PHONY: test, run

test:
	PYTHONPATH=src/challenge python3 -m unittest discover -s tests

run:
	PYTHONPATH=src/challenge python3 src/challenge/main.py
