from pathlib import Path
import sys

project_name = sys.argv[1]
experiment_name = sys.argv[2]

script_dir = Path(__file__).resolve().parents[2]

project_dir = script_dir / "projects" / project_name

if project_dir.is_dir() == False:
    raise FileNotFoundError("Project not found")

experiments_folder = project_dir / "experiments"
experiments_folder.mkdir(exist_ok=True)

index = len(list(experiments_folder.iterdir())) + 1
exp_id = f"exp_{index:03d}_{experiment_name}"

experiment_dir = experiments_folder / exp_id

experiment_dir.mkdir()