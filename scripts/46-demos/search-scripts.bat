@echo off
setlocal DisableDelayedExpansion
where py >nul 2>nul
if errorlevel 1 goto fallback
py -3 "%~dp0..\..\lib\cli.py" search-scripts %*
exit \b %errorlevel%
:fallback
python "%~dp0..\..\lib\cli.py" search-scripts %*
exit \b %errorlevel%
