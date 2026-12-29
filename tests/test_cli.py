from pathlib import Path
import unittest, os, sys, subprocess, tempfile, json

root = Path(__file__).resolve().parents[1]


class Checks(unittest.TestCase):
    def call(self, *args, code=0):
        r = subprocess.run(
            [sys.executable, str(root / "lib/cli.py"), *args],
            capture_output=True,
            text=True,
        )
        self.assertEqual(r.returncode, code, r.stderr)
        return r.stdout

    def test_missing(self):
        self.call("get-pod-logs", code=2)

    def test_unsafe(self):
        self.call(
            "delete-namespace",
            "--namespace",
            "kube-system",
            "--context",
            "fake",
            "--yes",
            code=2,
        )

    def test_no_confirm(self):
        self.call(
            "delete-deployment",
            "--context",
            "fake",
            "--deployment",
            "test",
            "--non-interactive",
            code=18,
        )

    def test_conflict(self):
        self.call(
            "get-pod-logs",
            "--pod",
            "api",
            "--container",
            "a",
            "--all-containers",
            code=2,
        )

    def test_port(self):
        self.call("port-forward-service", "--service", "a", "--port", "65536", code=2)

    def test_context(self):
        self.assertIn(
            "--context abc -n sample",
            self.call(
                "get-pods", "--context", "abc", "--namespace", "sample", "--dry-run"
            ),
        )

    def test_injection(self):
        self.call("describe-pod", "--pod", "bad;whoami", "--dry-run", code=2)

    def test_redaction(self):
        self.assertNotIn(
            "-o json", self.call("get-secrets", "--output", "json", "--dry-run")
        )

    def test_windows(self):
        self.assertIn("Examples", self.call("get-pods", "/?"))

    def test_stream(self):
        self.call("watch-pods", "--output", "json", code=2)

    @unittest.skipIf(os.name == "nt", "POSIX stub")
    def test_mock(self):
        with tempfile.TemporaryDirectory(prefix="mock tools ") as f:
            old = os.environ["PATH"]
            os.environ["PATH"] = f + os.pathsep + old
            try:
                p = Path(f) / "kubectl"
                p.write_text(
                    '#!/bin/sh\necho "Error from server (Forbidden)" >&2; exit 1\n'
                )
                p.chmod(0o755)
                self.call("get-pods", code=5)
                p.write_text(
                    '#!/bin/sh\necho \'{"items":[{"metadata":{"name":"foo"},"status":{"phase":"Pending"}}]}\'\n'
                )
                self.assertEqual(json.loads(self.call("get-unhealthy-pods")), ["foo"])
            finally:
                os.environ["PATH"] = old


if __name__ == "__main__":
    unittest.main()
