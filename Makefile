.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2066 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2066 demo
grafico:
	./bin/ara2066 grafico assets/grafico.svg
serve:
	./bin/ara2066 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2066 grafico /tmp/ara2066-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2066-grafico-check.svg
	./bin/ara2066 demo > /dev/null
	./bin/ara2066 assess exemplo/cenario.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
