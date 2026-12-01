# Antennal sensory circuit prototype

Status: exploratory reduced model, published reproduction incomplete.

Set up with Python 3.14 in PowerShell from this directory. The data preparation step downloads about 87 MB from the authors and verifies the input checksums.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prepare_data.py
.\.venv\Scripts\python.exe run.py
.\.venv\Scripts\python.exe -m unittest test_model -v
```

Output: results/demo.png, rates.csv and controls.json. No Microduck files were edited. Robot integration was skipped because an antennal grooming interneuron response does not provide a justified duck locomotion command.

Source: Shiu et al. (2024), A Drosophila computational brain model reveals sensorimotor processing, https://doi.org/10.1038/s41586-024-07763-9 ; author repository https://github.com/philshiu/Drosophila_brain_model . Pinned revision: the REVISION constant in prepare_data.py. Data preparation retrieves the author repository license into sources/LICENSE. AI wrote this prototype; the user has not yet reviewed or explained it.

See CHECKPOINT.md for unfinished scientific requirements.
