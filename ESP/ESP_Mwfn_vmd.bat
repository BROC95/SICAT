@echo off
echo Archivo a analizar: %1
Multiwfn %1  <  ESP_c.txt 
VMD -e ESP.vmd

