#!/bin/bash

rm -f paper.aux paper.bbl paper.blg paper.run.xml paper.toc paper.lof paper.lot paper.out paper.blg paper.log paperNotes.bib

pdflatex paper
bibtex paper
pdflatex paper
pdflatex paper

rm -f paper.aux paper.bbl paper.blg paper.run.xml paper.toc paper.lof paper.lot paper.out paper.blg paper.log paperNotes.bib

