
import subprocess, tempfile

def run_code(code: str):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:
        f.write(code.encode("utf-8"))
        path = f.name
    result = subprocess.run(["python", path], capture_output=True, text=True)
    return result.stdout, result.stderr
