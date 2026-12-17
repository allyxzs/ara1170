.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1170 demo
grafico:
	./bin/ara1170 grafico assets/grafico.svg
serve:
	./bin/ara1170 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1170 grafico /tmp/ara1170-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1170-grafico-check.svg
	./bin/ara1170 demo > /dev/null
	./bin/ara1170 rotina exemplo/rotina.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
