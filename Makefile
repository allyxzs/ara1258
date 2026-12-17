.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1258 demo
grafico:
	./bin/ara1258 grafico assets/grafico.svg
serve:
	./bin/ara1258 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1258 grafico /tmp/ara1258-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1258-grafico-check.svg
	./bin/ara1258 demo > /dev/null
	./bin/ara1258 automate exemplo/regras.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
