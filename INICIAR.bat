@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
 py -3 servidor.py
 pause
 exit /b
)
where python >nul 2>nul
if not errorlevel 1 (
 python servidor.py
 pause
 exit /b
)
echo Python 3 nao encontrado. Requer Python 3 gratuito.
pause
