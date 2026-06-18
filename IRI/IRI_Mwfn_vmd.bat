@echo off
echo Archivo a analizar: %1
Multiwfn %1  <  IRI_c.txt 
python scatter_iri.py
VMD -e IRIfill.vmd
VMD -e IRIpifill.vmd