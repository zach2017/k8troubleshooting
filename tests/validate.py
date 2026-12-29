from pathlib import Path
import sys, os, subprocess, json, concurrent.futures, shutil

root = Path(__file__).resolve().parents[1]
os.chdir(root)


def run(*args):
    return subprocess.run(args, capture_output=True, check=True).stdout


for test in ["parity", "test_cli"]:
    print(run(sys.executable, "tests/" + test + ".py").decode())


def shell(p):
    if os.name == "nt":
        run("cmd.exe", "/d", "/c", str(p), "/ T".replace(" T", "?"))
    else:
        run("bash", "-n", str(p))


files = list(root.glob("scripts/*/*." + ("bat" if os.name == "nt" else "sh")))
assert len(files) == len(json.loads(Path("config/tasks.json").read_text()))
list(concurrent.futures.ThreadPoolExecutor(6).map(shell, files))
print("Launchers checked", len(files))
if not shutil.which("helm"):
    sys.exit("Install Helm to check charts")
for p in root.glob("helm/*"):
    run("helm", "lint", p)
    run("helm", "template", "lab", p)
for a in root.glob("applications/java-*"):
    run(
        "helm",
        "template",
        "lab",
        "helm/java-application",
        "--set",
        "name=" + a.name + ",keycloakIP=10.0.0.1",
    )
print("Helm checks passed")
