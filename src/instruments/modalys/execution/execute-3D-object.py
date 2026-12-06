import os
import argparse
import json
import subprocess
import numpy as np
from pathlib import Path
import shutil

def execute_3D_object(function_name, param1, param2, param3, start_s, end_s, start_t, end_t, save, samples, modes, s_max, t_max):

    print("SCRIPT STARTED", flush=True)

    list_of_s = np.linspace(start_s, end_s, samples)
    list_of_t = np.linspace(start_t, end_t, samples)

    points = []

    for s in list_of_s:
        for t in list_of_t:
            points.append([s, t])

    metadata = {
        "function_name": function_name,
        "parameters": [p for p in [param1, param2, param3] if p is not None],
        "start_s": start_s,
        "end_s": end_s,
        "start_t": start_t,
        "end_t": end_t,
        "save": save,
        "modes": modes,
        "s_max": s_max,
        "t_max": t_max,
        "points": points
    }

    output_dir = Path(__file__).resolve().parent / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)

    index = len(os.listdir(output_dir))

    experiment_dir = output_dir / f"{index:03d}_{function_name}"
    experiment_dir.mkdir()

    metadata_path = experiment_dir / f"{function_name}_metadata.json"

    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4)

    return experiment_dir, metadata_path

def convert_aiff_to_wav(experiment_dir):

    aiff_files = list(experiment_dir.glob("*.aiff"))

    for aiff_path in aiff_files:

        wav_path = aiff_path.with_suffix(".wav")

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i", str(aiff_path),
                "-c:a", "pcm_s24le",
                str(wav_path)
            ],
            check=True
        )

        aiff_path.unlink()

        print(f"Converted: {aiff_path.name} -> {wav_path.name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("function_name")
    parser.add_argument("start_s", type=float)
    parser.add_argument("end_s", type=float)
    parser.add_argument("start_t", type=float)
    parser.add_argument("end_t", type=float)
    parser.add_argument("param1", type=float)
    parser.add_argument("--param2", type=float)
    parser.add_argument("--param3", type=float)
    parser.add_argument("--save", action="store_true")
    parser.add_argument("--samples", type=int, default=2)
    parser.add_argument("--modes", type=int, default=30)
    parser.add_argument("--s_max", type=float, default=1.)
    parser.add_argument("--t_max", type=float, default=1.)

    args = parser.parse_args()

    project_dir = Path(__file__).resolve().parent
    lua_script = project_dir / "3D-object.lua"

    print("1. Arguments parsed", flush=True)

    experiment_dir, metadata_path = execute_3D_object(
        args.function_name, 
        args.param1, 
        args.param2, 
        args.param3, 
        args.start_s, 
        args.end_s, 
        args.start_t, 
        args.end_t, 
        args.save, 
        args.samples, 
        args.modes,
        args.s_max,
        args.t_max
    )

    # Pass metadata location to Modalys
    env = os.environ.copy()
    env["MODALYS_METADATA"] = str(metadata_path.resolve())
    env["MODALYS_EXPERIMENT_DIR"] = str(experiment_dir.resolve())

    print("2. Metadata generated:", metadata_path, flush=True)

    print("3. Launching Modalys", flush=True)

    result = subprocess.run(
        [
            r"C:\Program Files\Modalys\bin\modalys.exe",
            "--batch",
            str(lua_script)
        ],
        cwd=lua_script.parent,
        env=env,
        check=False,
        capture_output=True,
        text=True
    )

    print(result.stdout)
    print(result.stderr)
    print("Exit code:", result.returncode)

    convert_aiff_to_wav(experiment_dir)

    if not args.save:
        shutil.rmtree(experiment_dir)


    