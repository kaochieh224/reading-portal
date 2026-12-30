"""Run Blender without altering user preferences or using the GPU. Python stdlib only."""
from pathlib import Path
import os
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
from config import WORK, THREADS


def run():
    path = (os.environ.get("BLENDER") or shutil.which("blender") or
            Path(os.environ.get("PROGRAMFILES", ""))/"Blender Foundation"/"Blender 4.5"/"blender.exe")
    cache = WORK / "blender"
    cache.mkdir(exist_ok=True, parents=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS=str(THREADS),
               BLENDER_USER_RESOURCES=str(cache), TMP=str(cache), TEMP=str(cache),
               BLENDER_USER_EXTENSIONS=str(cache/"extensions"))
    task = {"--audit": "contact.py", "--batch": "production.py"}.get(
        sys.argv[1] if len(sys.argv) > 1 else "", "render.py")
    cmd = [str(path), "-b", "--factory-startup", "-t", str(THREADS),
           "--python-exit-code", "1", "--python", str(Path(__file__).with_name(task)),
           "--", *sys.argv[1:]]
    child = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             env=env, text=True, encoding="utf8", errors="replace")
    for line in child.stdout:
        if not line.startswith(("Fra:", "Saved:", "Time:", "Blender ", "  Time:")) and line.strip():
            print(line.rstrip(), flush=True)
    sys.exit(child.wait())


if __name__ == "__main__":
    run()

