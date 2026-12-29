"""Private logical snapshots of the lab PostgreSQL database."""

import hashlib, os, json, subprocess, sys, datetime
from pathlib import Path


def database(d, restore, fail):
    f = Path(d["file"])
    check = f.with_suffix(f.suffix + ".json")
    argv = ["kubectl", "--context", d["context"], "-n", d["namespace"], "exec"]

    def digest():
        h = hashlib.sha256()
        with f.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()

    if restore:
        if json.loads(check.read_text())["sha256"] != digest():
            fail("Snapshot integrity check failed", 8)
        with f.open("rb") as data:
            subprocess.run(
                argv
                + [
                    "-i",
                    "postgresql-0",
                    "--",
                    "pg_restore",
                    "--exit-on-error",
                    "--single-transaction",
                    "--no-owner",
                    "-U",
                    "keycloak",
                    "-d",
                    "keycloak",
                ],
                stdin=data,
                check=True,
                timeout=int(d["timeout"]),
            )
    else:
        if check.exists():
            fail("Choose a new snapshot path", 17)
        with open(
            os.open(f, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb"
        ) as stream:
            subprocess.run(
                argv
                + [
                    "postgresql-0",
                    "--",
                    "pg_dump",
                    "-Fc",
                    "-U",
                    "keycloak",
                    "keycloak",
                ],
                stdout=stream,
                check=True,
                timeout=int(d["timeout"]),
            )
        check.write_text(
            json.dumps(
                dict(
                    sha256=digest(),
                    context=d["context"],
                    namespace=d["namespace"],
                    time=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                )
            )
        )
