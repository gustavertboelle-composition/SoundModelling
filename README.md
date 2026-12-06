# Resynthesis

## Overview

This project is for analysing the partials of .wav files using FFT analysis, as well as synthesizing sounds using techniques like additive synthesis and cross synthesis.

## Capabilities

- To extract partials from a given window of a .wav sample.
- To track the evolution of partials in a given .wav sample. Note that partials are treated as static, so the script only tracks amplitude envelopes.
- To reconstruct the original sound material as a sum of sine waves.
- Experiment with additional manipulation of the source material.

## Architecture

```
Resynthesis/
│
├── README.md
├── requirements.txt
│
├── src/
│   └── resynthesis/
│       ├── __init__.py
│       ├── create_project.py
│       ├── create_experiment.py
│       ├── analysis/
│       ├── tracking/
│       ├── synthesis/
│       ├── visualization/
│       └── data/
│
├── projects/
│   ├── project_001/
│   │   ├── input/
│   │   ├── data/
│   │   ├── output/
│   │   └── experiments/
│   │
│   ├── project_002/
│   │   ├── input/
│   │   ├── data/
│   │   ├── output/
│   │   └── experiments/
│   │
│   └── project_003/
│       ├── input/
│       ├── data/
│       ├── output/
│       └── experiments/
│           ├── exp_001/
│           │   ├── config.json
│           │   ├── data/
│           │   ├── output/
│           │   └── results.json
│           │
│           ├── exp_002/
│           │   ├── config.json
│           │   ├── data/
│           │   ├── output/
│           │   └── results.json
│           │
│           └── exp_003/
│               ├── config.json
│               ├── data/
│               ├── output/
│               └── results.json
│
└── tests/

```

## Directory Explanation

- `src/` contains all shared project code
- `tests/` contains all unit tests
- `projects/` holds the sub-directories at the project-level.
- `project/project_*/` folder contains `input/`, `data/`, `output/`, `experiments/` and `project.json`. 
- `project/project_*/experiments/` mirrors the structure of `projects/` in order to hold its inputs and outputs separately from deliverables.

## Usage

Run `create_project.py` with the name of the project as the first argument in order to create a new project directory.

Run `create_experiment.py` with the name of the project and the name of the experiment as the first two arguments. Project must exist already and experiments must be uniquely named.

## Methodology

