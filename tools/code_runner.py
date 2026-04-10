import subprocess

def run_script(path):
    try:
        result = subprocess.run(
            ["python3", path],
            capture_output=True,
            text=True
        )
        return result.stdout, result.stderr
    except Exception as e:
        return "", str(e)