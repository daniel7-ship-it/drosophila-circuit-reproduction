# Antennal sensory circuit prototype

I lead this personal project and set its research goals. I use AI assistance to write, debug, and test the Python code as I work through the circuit model and simulator.

Status: exploratory reduced model, published reproduction incomplete.

Set up with Python 3.14 in PowerShell from this directory. The data preparation step downloads about 87 MB from the authors and verifies the input checksums.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prepare_data.py
.\.venv\Scripts\python.exe run.py
.\.venv\Scripts\python.exe -m unittest test_model -v
```

Output: results/demo.png, rates.csv and controls.json. No Microduck files were edited. Robot integration was skipped because an antennal grooming interneuron response does not provide a justified duck locomotion command.

Source: Shiu et al. (2024), A Drosophila computational brain model reveals sensorimotor processing, https://doi.org/10.1038/s41586-024-07763-9 ; author repository https://github.com/philshiu/Drosophila_brain_model . Pinned revision: the REVISION constant in prepare_data.py. Data preparation retrieves the author repository license into sources/LICENSE.

See CHECKPOINT.md for unfinished scientific requirements.


## Watch the circuit drive a Microduck reflex

Use Windows with 64-bit Python 3.12 (including Tk), Git, and a graphical desktop. The circuit uses Python 3.14 in its own environment.
After the circuit setup above, run these commands from the repository root:

```powershell
py -3.12 -m venv microduck/.venv
.\microduck\.venv\Scripts\python.exe -m pip install -r microduck/requirements.txt
.\microduck\.venv\Scripts\python.exe -m pip install torch==2.14.1+cpu --index-url https://download.pytorch.org/whl/cpu
.\microduck\.venv\Scripts\python.exe microduck/setup_assets.py
.\Open-Microduck-Reflex.cmd
```

Click **Induce Right** to steer through the synthetic electrode decoder. While
the duck turns, try **Weak tap**, **Tap antenna**, and **Strong tap**. The graph
shows cumulative aBN1 spikes. A tap that yields at least 20 spikes in one second
triggers the illustrative nod. Uncheck **Fly pathway enabled** and repeat the
tap to compare. These are simulated neural signals and a reduced fly model with
a hand-designed robot gesture. Reproduction of the published subtype response
remains open.

Run the matched steering and reflex check with:

```powershell
$env:PYTHONPATH = 'microduck/src'
.\microduck\.venv\Scripts\python.exe -m unittest test_fly_reflex -v
```

The [Pollen Robotics scene](https://github.com/pollen-robotics/microduck_rl) and
[pretrained policy](https://huggingface.co/pollen-robotics/microduck-policies)
are downloaded at pinned revisions. Their licenses apply separately. The
bundled electrode-decoder checkpoints were trained on synthetic signals for this
project's Microduck integration.
