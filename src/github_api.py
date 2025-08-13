import os
import subprocess
from auth import load_token

def run_gh_command(args: list):
    token = load_token()
    if not token:
        raise RuntimeError("No GitHub token found. Please log in first.")
    
    env = os.environ.copy()
    env["GITHUB_TOKEN"] = token

    result = subprocess.run(["gh"] + args, env=env, text=True, capture_output=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())
    
    return result.stdout
