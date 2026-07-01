import subprocess

def run_flake8(filename):
    result = subprocess.run(
        ["flake8", filename],
        capture_output=True,
        text=True
    )
    return result.stdout if result.stdout else "No style issues found."

def run_black(filename):
    result = subprocess.run(
        ["black", "--check", filename],
        capture_output=True,
        text=True
    )
    return result.stdout if result.stdout else "Code formatting is correct."

def run_radon(filename):
    result = subprocess.run(
        ["radon", "cc", filename],
        capture_output=True,
        text=True
    )
    return result.stdout