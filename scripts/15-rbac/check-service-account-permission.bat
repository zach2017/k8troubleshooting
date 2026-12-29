@echo off
setlocal DisableDelayedExpansion
where py >nul 2>nul
if errorlevel 1 goto fallback
py -3 "%~dp0..\..\lib\cli.py" check-service-account-permission %*
exit \b %errorlevel%
:fallback
python "%~dp0..\..\lib\cli.py" check-service-account-permission %*
exit \b %errorlevel%
