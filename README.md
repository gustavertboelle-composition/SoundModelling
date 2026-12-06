# Sound Modelling

## Overview

This project has two major components:
1. **Sound analysis and synthesis**: Done in Python and using audio samples. 
2. **Physical instrument modelling**: Done in Lua using IRCAM Modalys, with pipeline orchestration done in Python.

Also note that this is just a small passion project, so it's both unfinished and a little buggy.
## Capabilities

### Resynthesis
- Extract spectral partials from a selected window of a WAV recording.
- Track partial frequencies and amplitudes over time.
- Reconstruct audio by synthesizing tracked partials as sine waves.
- Apply additional processing, including cross-synthesis.

### Instruments
- Define custom Modalys instruments using 3D parametric surfaces and other Modalys features.
- Generate samples across combinations of instrument parameters.
- Analyze experiment spectra and classify pitch material as intervals or chords using `pitch_material.json`.
## Architecture

The repository has a Python package, standalone analysis tools, Modalys instrument scripts, and project data:

```text
src/
+-- resynthesis/                 # Package: audio analysis and resynthesis
|   +-- analysis/                # Spectrum frames, peaks, and partial tracking
|   +-- data/                    # Shared data structures
|   +-- synthesis/               # Additive and cross synthesis
|   +-- create_project.py        # Project folder scaffold
|   `-- create_experiment.py     # Experiment folder scaffold
+-- analysis/                    # Spectrum extraction and classification scripts/data
`-- instruments/modalys/         # Modalys Lua, geometry, and execution tools
projects/                        # Per-project input, data, output, experiments
tests/                           # Automated tests
requirements.txt                 # Python dependencies
pyproject.toml                   # Package metadata and src layout
```

Each project created by `create_project.py` contains `input/`, `data/`, `output/`, and `experiments/`. Experiments are stored under that project's `experiments/` directory. The current scaffold script creates the experiment directory only; it does not yet populate configuration or result files.
## Usage

Install the Python dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

Create a project and then an experiment. Run these commands from the repository root; the scripts resolve `projects/` relative to their own location:

```bash
python src/resynthesis/create_project.py my_project
python src/resynthesis/create_experiment.py my_project first_trial
```

The experiment directory is given a generated name such as `exp_001_first_trial`. Its number is based on the number of entries already in the experiments directory. Project names should be new because project creation uses `mkdir()` without allowing an existing project directory.

The main audio scripts can also be run directly. For example, generate tracked partials from a WAV file by specifying frequency spacing and duration:

```bash
python src/resynthesis/analysis/generate_partials_json.py path/to/input.wav 1.0 2.0
```

Optional analysis settings, including start time, channel, prominence, tracking tolerance, and frame rate, are available as command-line flags. Add `--help` to a script for its full argument list. Additive synthesis accepts a partials JSON file and writes a resynthesized WAV:

```bash
python src/resynthesis/synthesis/additive_synthesis.py path/to/partials.json
```

Some scripts write outputs relative to the input file or their own source directories. Modalys tools also require the Modalys executable and are not covered by the Python dependency installation above.

## Requirements

### Python
- Python 3.14 or compatible version
- Dependencies listed in `requirements.txt`

### Physical modelling
- IRCAM Modalys 4.0.0
- Modalys executable accessible from the command line

**Note:** You have to obtain IRCAM Modalys separately.

