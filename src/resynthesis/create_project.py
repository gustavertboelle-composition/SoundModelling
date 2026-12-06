from pathlib import Path
import sys

project_name = sys.argv[1]

script_dir = Path(__file__).resolve().parents[2]
project = script_dir / "projects" / project_name

project.mkdir()

directories = [
    "input",
    "data",
    "output",
    "experiments"
]

for directory in directories:
    project_dir = project / directory
    project_dir.mkdir(exist_ok=True)