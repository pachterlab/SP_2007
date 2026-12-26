PYTHON = python3
export MPLCONFIGDIR := $(CURDIR)/build/mpl
export XDG_CACHE_HOME := $(CURDIR)/build/cache

.PHONY: check figures notes verify

check:
	mkdir -p build
	$(PYTHON) reproduction/check.py > build/tables.txt
	diff -u reproduction/results.txt build/tables.txt
	cat build/tables.txt
	$(PYTHON) math/verify.py > build/math.txt
	diff -u math/results.txt build/math.txt
	cat build/math.txt
	sh software/test.sh
	sh software/queue-test.sh

figures:
	mkdir -p build
	$(PYTHON) reproduction/check.py > build/tables.txt
	diff -u reproduction/results.txt build/tables.txt
	$(PYTHON) reproduction/plot.py
	$(PYTHON) reproduction/figure3.py > build/figure3.txt
	diff -u reproduction/figure3.txt build/figure3.txt

notes:
	mkdir -p build
	@set -e; for file in math/theorem review/AMAP; do \
	  for pass in 1 2; do \
	    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build "$$file.tex" > "build/$${file##*/}.txt" || { tail -40 "build/$${file##*/}.txt"; exit 1; }; \
	  done; \
	  cp "build/$${file##*/}.pdf" "$$file.pdf"; \
	done

verify:
	$(PYTHON) provenance/manifest.py
