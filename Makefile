SPHINXOPTS  ?=
SPHINXBUILD ?= sphinx-build
SOURCEDIR   = docs
BUILDDIR    = docs/_build

.PHONY: help html pdf epub clean install

help:
	@echo "Commandes disponibles :"
	@echo "  make install  — Installer les dépendances"
	@echo "  make html     — Générer le site HTML"
	@echo "  make pdf      — Générer le PDF via LaTeX"
	@echo "  make epub     — Générer l'ePub"
	@echo "  make clean    — Supprimer les fichiers générés"

install:
	pip install -r requirements.txt

html:
	$(SPHINXBUILD) -M html $(SOURCEDIR) $(BUILDDIR) $(SPHINXOPTS)
	@echo "Site disponible dans : $(BUILDDIR)/html/index.html"

pdf:
	$(SPHINXBUILD) -M latexpdf $(SOURCEDIR) $(BUILDDIR) $(SPHINXOPTS)
	@echo "PDF disponible dans : $(BUILDDIR)/latex/cours-python-cesag.pdf"

epub:
	$(SPHINXBUILD) -M epub $(SOURCEDIR) $(BUILDDIR) $(SPHINXOPTS)
	@echo "ePub disponible dans : $(BUILDDIR)/epub/"

clean:
	$(SPHINXBUILD) -M clean $(SOURCEDIR) $(BUILDDIR) $(SPHINXOPTS)
