@echo off
echo Archivo a analizar: %1
Multiwfn %1  <  NCI_c.txt 
python scatter_rdg.py
