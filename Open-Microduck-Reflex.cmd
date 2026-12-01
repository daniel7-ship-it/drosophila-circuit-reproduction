@echo off
cd /d "%~dp0"
set "PYTHONPATH=%CD%\microduck\src"
"microduck\.venv\Scripts\python.exe" -m neuralduck.interactive_demo %*
