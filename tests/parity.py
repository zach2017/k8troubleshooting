import sys, contextlib, io, subprocess, shlex
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from cli import *

for n, t in TASKS.items():
    path = ROOT / "scripts" / t["group"] / n
    assert n + ' "$@"' in path.with_suffix(".sh").read_text()
    assert n + " %*" in path.with_suffix(".bat").read_text()
    with contextlib.redirect_stdout(io.StringIO()) as out:
        main(n, ["--help"])
        assert n in out.getvalue()
        args = shlex.split(sample(n))[1:]
        if "--dry-run" not in args:
            args.append("--dry-run")
        main(n, args)
print("Help, routing and preview:", len(TASKS))
