@echo off
echo [1/4] Creating Virtual Environment...
python -m venv venv

echo [2/4] Activating Environment and Installing Requirements...
call .\venv\Scripts\activate
pip install pytest
pip install -e .

echo [3/4] Creating VS Code Settings fix...
if not exist .vscode mkdir .vscode
echo { "python.analysis.extraPaths": ["./src"], "python.defaultInterpreterPath": "./venv/Scripts/python.exe" } > .vscode/settings.json

echo [4/4] Testing the installation...
pytest
pause