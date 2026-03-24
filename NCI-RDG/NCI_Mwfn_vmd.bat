@echo off
echo Archivo a analizar: %1
Multiwfn %1  <  NCI_c.txt 
python scatter_rdg.py
VMD -e RDGfill.vmd
VMD -e RDGfill_pro.vmd