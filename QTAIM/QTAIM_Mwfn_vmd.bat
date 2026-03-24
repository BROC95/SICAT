@echo off
echo Archivo a analizar: %1
Multiwfn %1  <  QTAIM_c.txt 
VMD -e QTAIM.vmd