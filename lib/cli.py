"""Cross-platform task runner. Never source profiles or pass commands through a shell."""

import argparse, sys, os, json, re, subprocess, shutil, shlex, csv, html, io, pathlib, platform
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASKS = json.loads((ROOT / "config/tasks.json").read_text())
VAR = re.compile(r"\{([a-z][a-z0-9-]*)\}")
DEFAULT = dict(
    namespace="demo",
    port="8080",
    tag="1.0.0",
    replicas="1",
    timeout="300",
    issuer="https://keycloak.demo.local:8443/realms/demorealm",
    prometheus="http://127.0.0.1:9090",
    step="30s",
    root=str(ROOT),
)
DEFAULT["null"] = os.devnull
DEFAULT["target-port"] = "8080"
PROFILES = "kind aks generic docker-desktop onprem airgap".split()


def fail(msg, code=2):
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def params(t):
    return sorted(set(VAR.findall(" ".join(t["cmd"]))) - {"root", "null"})


def sample(n, win=False):
    t = TASKS[n]
    c = t["cmd"]
    args = params(t)
    if (
        c[0] in ["k", "h", "i", "@demo", "@restore", "@peer", "@queue"]
        and t["risk"] != "read"
        and "context" not in args
    ):
        args = ["context"] + args
    vals = dict(
        revision="1",
        context="kind-demo",
        deployment="java-api-server",
        pod="api-123",
        file="resource.yaml",
        image="nginx",
        tag="1.27.5",
        name="sample",
        service="java-api-server",
        query="up",
        node="demo-worker",
        host="localhost",
        directory=".",
        selector="app=api",
        label="team=lab",
        url="https://example.org",
        chart="./helm/java-application",
        values="values.yaml",
        registry="example",
        cluster="demo",
    )
    return (
        ("" if win else "./")
        + n
        + (".bat" if win else ".sh")
        + "".join(
            " --" + k + " " + vals.get(k, DEFAULT.get(k, "example")) for k in args
        )
        + (" --dry-run" if t["risk"] != "read" else "")
    )


def parser(n):
    t = TASKS[n]
    c = t["cmd"]
    tool = c[0]
    args = params(t)
    cmd = " ".join(c)
    risk = t["risk"]
    p = argparse.ArgumentParser(
        prog=n,
        allow_abbrev=False,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description=t["note"]
        + "\n\nOperation  "
        + cmd
        + "\nRisk       "
        + risk
        + (
            " · possible disruption"
            if risk != "read"
            else " · no intended cluster changes"
        )
        + "\nRuntime    Python 3.10+ and "
        + dict(k="kubectl", h="helm", i="istioctl").get(
            tool, tool if not tool.startswith("@") else "the tools listed in the guide"
        ),
        epilog=f"""Examples from this folder
  {sample(n)}
  {sample(n, True)}
Result   Native command output or a structured report. Empty lists may reflect scope.
Access   Use the least privilege for the operation above. Check with kubectl auth can-i.
Errors   Check the context, namespace, tool versions and permission before retrying.
Related  check-prerequisites, get-current-context, diagnose-namespace
Codes    0 success, 1 command error, 2 input, 3 missing tool, 4 unavailable,
         5 denied, 6 missing, 7 timeout, 8 validation, 15 unhealthy, 17 conflict,
         18 cancelled, 19 incomplete. See README.md for more.
Docs     https://kubernetes.io/docs/reference/kubectl/   https://helm.sh/docs/
""",
    )
    p.add_argument("--version", action="version", version="1.0.0")
    for k in [
        "profile",
        "context",
        "namespace",
        "kubeconfig",
        "timeout",
        "output",
        "output-file",
    ] + sorted(set(args) - {"profile", "context", "namespace", "timeout"}):
        p.add_argument(
            "--" + k,
            dest=k,
            help=(
                "default " + DEFAULT[k]
                if k in DEFAULT
                else "required unless configured"
                if k in args
                else "optional"
            ),
        )
    for k in [
        "yes",
        "dry-run",
        "verbose",
        "non-interactive",
        "explain",
        "examples",
        "no-color",
    ]:
        p.add_argument("--" + k, action="store_true", dest=k)
    if (
        tool in ["h", "helm"]
        and "-f" not in c
        and c[1] in ("install", "upgrade", "template", "lint")
    ):
        p.add_argument("--values")
    if tool == "az" and "subscription" not in args:
        p.add_argument("--subscription")
    if c[:2] == ["k", "get"] and len(c) > 2 and not c[2].startswith("--raw"):
        if "-A" not in c and "-n" not in c and risk == "read":
            p.add_argument("--all-namespaces", action="store_true")
        if "-l" not in c:
            p.add_argument("--selector")
    if c[:2] == ["k", "logs"]:
        for k in [
            "tail",
            "since",
            "since-time",
            "search",
            "exclude",
            "max-pods",
            "severity",
        ] + ([] if "container" in args else ["container"]):
            p.add_argument("--" + k, dest=k)
        for k in ["previous", "timestamps", "follow", "all-containers"]:
            p.add_argument("--" + k, dest=k, action="store_true")
    return p


def config(t, opt):
    profile = opt.get("profile") or os.getenv("TOOLKIT_PROFILE", "generic")
    if profile not in PROFILES:
        fail("Unknown profile")
    d = DEFAULT.copy()
    if t["namespace"]:
        d["namespace"] = t["namespace"]
    keys = (
        set(DEFAULT)
        | set(params(t))
        | {
            "context",
            "cluster",
            "registry",
            "resource-group",
            "subscription",
            "kubeconfig",
            "image",
        }
    )
    for path in [ROOT / "config/defaults.env", ROOT / "config" / (profile + ".env")]:
        if path.exists():
            for line in path.read_text().splitlines():
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                key, sep, value = line.partition("=")
                if not sep:
                    fail("Use KEY=value in profiles")
                key = key.strip().lower().replace("_", "-")
                if key in keys - {"root", "null"}:
                    d[key] = value.strip()
    for k in keys - {"root", "null"}:
        env = "TOOLKIT_" + k.upper().replace("-", "_")
        if os.getenv(env):
            d[k] = os.getenv(env)
    d.update({k: v for k, v in opt.items() if v is not None})
    d["profile"] = profile
    if d.get("kubeconfig"):
        os.environ["KUBECONFIG"] = d["kubeconfig"]
    for k in params(t):
        if not d.get(k):
            fail("Required --" + k)
    for k, v in d.items():
        if not isinstance(v, str):
            continue
        if "\n" in v or "\r" in v or v.startswith("-"):
            fail("Unsafe value for " + k)
        if k in (
            "namespace",
            "name",
            "pod",
            "service",
            "deployment",
            "container",
            "node",
            "release",
            "cronjob",
        ) and (len(v) > 253 or not re.fullmatch("[a-z0-9](?:[.a-z0-9-]*[a-z0-9])?", v)):
            fail("Invalid resource name for " + k)
        if k in ["image", "tag"] and not re.fullmatch(r"[a-zA-Z0-9./:_-]+", v):
            fail("Invalid image or tag")
        if k in [
            "timeout",
            "port",
            "target-port",
            "replicas",
            "tail",
            "max-pods",
            "revision",
        ] and (
            not v.isdigit()
            or not (0 if k in ["replicas", "tail"] else 1)
            <= int(v)
            <= (65535 if "port" in k else 86400)
        ):
            fail("Invalid " + k)
    if d.get("output") and d["output"] not in [
        "json",
        "yaml",
        "text",
        "table",
        "html",
        "csv",
        "markdown",
    ]:
        fail("Unsupported output")
    if d.get("output-file") and Path(d["output-file"]).exists():
        fail("Output already exists", 17)
    if (
        d.get("container")
        and d.get("all-containers")
        or d.get("since")
        and d.get("since-time")
    ):
        fail("Conflicting log options")
    return d


def invoke(cmd, d, data=None, check=True, stream=False):
    if d.get("verbose"):
        print(shlex.join(cmd), file=sys.stderr)
    try:
        r = subprocess.run(
            cmd,
            input=data,
            capture_output=not stream,
            timeout=int(d["timeout"]) if not stream else None,
        )
    except FileNotFoundError:
        fail("Missing command " + cmd[0], 3)
    except subprocess.TimeoutExpired:
        fail("Command timed out", 7)
    if r.returncode and check:
        err = (r.stderr or b"").decode(errors="replace")
        status = next(
            (
                v
                for k, v in [
                    ("forbidden", 5),
                    ("notfound", 6),
                    ("not found", 6),
                    ("unauthorized", 10),
                    ("connection refused", 4),
                    ("timed out", 7),
                    ("alreadyexists", 17),
                    ("x509", 12),
                ]
                if k in err.lower()
            ),
            1,
        )
        fail(err or "Command failed", status)
    return r


def vector(t, d):
    c = [VAR.sub(lambda m: d[m[1]], x) for x in t["cmd"]]
    tool = c[0]
    ctx = d.get("context")
    ns = d["namespace"]
    head = [dict(k="kubectl", h="helm", i="istioctl").get(tool, tool)]
    if tool in ["k", "h", "i"]:
        if ctx:
            head.extend(["--kube-context" if tool == "h" else "--context", ctx])
        if "-n" not in c and "-A" not in c and c[1] != "config":
            head.extend(["-A"] if d.get("all_namespaces") else ["-n", ns])
    if tool == "az" and d.get("subscription") and "--subscription" not in c:
        c += ["--subscription", d["subscription"]]
    if d.get("values") and "-f" not in c:
        c += ["-f", d["values"]]
    if c[:2] == ["k", "logs"]:
        for k in ["since", "since-time", "tail", "max-pods", "container"]:
            if d.get(k):
                c.extend(["--" + ("max-log-requests" if k == "max-pods" else k), d[k]])
        for k in ["previous", "timestamps", "follow", "all-containers"]:
            if d.get(k) and "--" + k not in c:
                c.append("--" + k)
    if d.get("selector") and "selector" not in params(t):
        c += ["-l", d["selector"]]
    if (
        c[:2] == ["k", "get"]
        and c[2] != "secrets"
        and not c[2].startswith("--raw")
        and (d.get("output") in ["json", "yaml"] or t["pattern"])
    ):
        if "-o" in c:
            j = c.index("-o")
            del c[j : j + 2]
        c += ["-o", "json" if t["pattern"] else d["output"]]
    return head + c[1:]


def emit(obj, d):
    fmt = d.get("output") or "text"
    if fmt not in ["json", "yaml", "text", "table", "html", "csv", "markdown"]:
        fail("Unknown output format")
    s = obj if isinstance(obj, str) else json.dumps(obj, indent=2, ensure_ascii=False)
    if fmt in ["json", "yaml"]:
        try:
            json.loads(s)
        except ValueError:
            if fmt == "json" or not d.get("native_yaml"):
                s = json.dumps({"output": s})
    if fmt == "html":
        s = (
            '<meta charset=utf-8><meta name=viewport content="width=device-width"><style>body{font:16px system-ui;margin:5%;color:#002d9c}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#edf5ff;padding:2em}</style><h1>Platform report</h1><pre>'
            + html.escape(s)
            + "</pre>"
        )
    if fmt == "markdown":
        s = "\n".join("    " + x for x in s.splitlines())
    if fmt == "csv":
        f = io.StringIO()
        w = csv.writer(f)
        w.writerow(["line", "content"])
        for i, x in enumerate(s.splitlines()):
            w.writerow([i + 1, "'" + x if x.startswith(("=", "+", "-", "@")) else x])
        s = f.getvalue()
    if d.get("output-file"):
        with open(d["output-file"], "x", encoding="utf8") as f:
            f.write(s)
    else:
        print(s.rstrip())


def main(n, argv):
    t = TASKS[n]
    p = parser(n)
    if any(x in argv for x in ["/?", "--help", "-h", "--examples", "--explain"]):
        p.print_help()
        return
    d = config(t, vars(p.parse_args(argv)))
    cmd = vector(t, d)
    tool = t["cmd"][0]
    d["native_yaml"] = "yaml" in cmd
    if d.get("all_namespaces") and "--namespace" in argv:
        fail("Choose a namespace or all namespaces")
    if d["dry-run"]:
        print("Preview only · " + shlex.join(cmd))
        return
    if t["risk"] != "read":
        if tool in ["k", "h", "i", "@demo", "@peer", "@queue", "@restore"] and not d.get(
            "context"
        ):
            fail("Choose --context explicitly or configure the profile")
        if n == "delete-namespace" and (
            d["namespace"] in ["default", "istio-system", "keda", "kube-system"]
            or d["namespace"].startswith("kube-")
        ):
            fail("Protected namespace")
        print(
            "Target",
            d.get("context", "local/account"),
            d["namespace"],
            shlex.join(cmd),
            file=sys.stderr,
        )
        if not d["yes"] and (
            d["non-interactive"]
            or not sys.stdin.isatty()
            or input("Type yes to proceed: ") != "yes"
        ):
            fail("Cancelled", 18)
    if n in [
        "install-istiod",
        "install-istio-base",
        "install-istio-gateway",
        "install-keda",
    ]:
        k = [
            "kubectl",
            "--context",
            d["context"],
            "get",
            "deployments",
            "-A",
            "-o",
            "json",
        ]
        dep = json.loads(invoke(k, d).stdout)["items"]
        for item in dep:
            m = item["metadata"]
            if (
                n == "install-keda"
                and "keda-operator" in m["name"]
                or n != "install-keda"
                and m["name"].startswith("istiod")
                and (m["namespace"] != "istio-system" or n != "install-istio-gateway")
            ):
                fail(
                    "Existing controller detected. Review ownership and use the existing installation.",
                    17,
                )
    if n == "search-logs" and not d.get("search"):
        fail("Supply --search")
    if tool == "@python":
        r = invoke([sys.executable, str(ROOT / cmd[1])], d, stream=True)
        return
    if tool == "@kc" and not os.environ.get("KC_CONFIG"):
        fail("Set KC_CONFIG to a protected credentials folder")
    if tool == "@kc":
        return invoke(
            [sys.executable, str(ROOT / "helm/keycloak-realm/manage.py"), *cmd[1:]],
            d,
            stream=True,
        )
    if tool.startswith("@"):
        from actions import action

        return action(n, cmd, d, invoke, emit, fail)
    stream = (
        any(x in cmd for x in ["port-forward", "--follow", "-w"])
        or (tool == "k" and "logs" in cmd and "-f" in cmd)
        or n in ["azure-login", "run-java-application"]
    )
    if stream and (d.get("output-file") or d.get("output")):
        fail("Streaming requires terminal output")
    r = invoke(cmd, d, stream=stream)
    if stream:
        return
    if r.stderr:
        sys.stderr.buffer.write(r.stderr)
    out = r.stdout.decode(errors="replace")
    if t["pattern"] and "get" in cmd:
        out = [
            x["metadata"]["name"]
            for x in json.loads(out)["items"]
            if re.search(
                t["pattern"],
                json.dumps(x.get("status", {}))
                + " "
                + (
                    "deletionTimestamp"
                    if x["metadata"].get("deletionTimestamp")
                    else ""
                ),
            )
        ]
    elif "logs" in cmd:
        out = "\n".join(
            x
            for x in out.splitlines()
            if (not t["pattern"] or re.search(t["pattern"], x, re.I))
            and all(d.get(k, "").lower() in x.lower() for k in ["search", "severity"])
            and (not d.get("exclude") or d["exclude"].lower() not in x.lower())
        )
    emit(out, d)


if __name__ == "__main__":
    try:
        main(sys.argv[1], sys.argv[2:])
    except KeyboardInterrupt:
        fail("Interrupted", 18)
    except (OSError, ValueError, KeyError) as e:
        fail(str(e), 8)
