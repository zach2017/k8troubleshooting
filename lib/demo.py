"""Single-use bootstrap for a disposable Kind cluster."""

import sys, os, json, secrets, base64, subprocess, shutil
from pathlib import Path


def deploy(root, d, invoke, fail):
    ctx = d["context"]
    if (
        d["profile"] != "kind"
        or not ctx.startswith("kind-")
        or d["namespace"] != "demo"
    ):
        fail(
            "Use --profile kind --context kind-NAME --namespace demo on a new lab cluster"
        )
    cluster = ctx[5:]

    def run(*args, data=None):
        r = invoke(list(args), d, data)
        return r.stdout.decode().strip()

    k = ["kubectl", "--context", ctx]

    def task(name, *args):
        print("Running", name, flush=True)
        p = subprocess.run(
            [
                sys.executable,
                str(root / "lib/cli.py"),
                name,
                "--context",
                ctx,
                "--yes",
                "--timeout",
                d["timeout"],
                *args,
            ]
        )
        if p.returncode:
            fail(name + " stopped", p.returncode)

    for binary in ["kind", "kubectl", "docker", "helm", "openssl", "keytool"]:
        if not shutil.which(binary):
            fail("Missing " + binary, 3)
    if cluster not in run("kind", "get", "clusters").splitlines():
        fail("Kind cluster unavailable")
    nodes = {
        x["metadata"]["name"]
        for x in json.loads(run(*k, "get", "nodes", "-o", "json"))["items"]
    }
    if not nodes or nodes != set(
        run("kind", "get", "nodes", "--name", cluster).splitlines()
    ):
        fail("Context and Kind nodes differ")
    spaces = [
        "database",
        "identity",
        "demo",
        "scaling",
        "istio-system",
        "istio-ingress",
        "keda",
    ]
    if set(spaces) & {
        x["metadata"]["name"]
        for x in json.loads(run(*k, "get", "ns", "-o", "json"))["items"]
    }:
        fail("Use a fresh cluster. Lab namespaces already exist.", 17)
    if not json.loads(run(*k, "get", "storageclasses", "-o", "json"))["items"]:
        fail("Storage class needed")
    local = Path("lab-tls").absolute()
    if local.exists():
        fail("Run from a fresh private folder")
    task("create-demo-ca")
    apps = sorted(p.name for p in (root / "applications").glob("java-*"))
    for app in apps:
        task("build-java-docker-image", "--name", app, "--image", app)
        task("load-java-image-kind", "--image", app, "--cluster", cluster)
    for s in spaces:
        task("create-namespace", "--namespace", s)

    def secret(ns, name, values, kind="Opaque"):
        obj = dict(
            apiVersion="v1",
            kind="Secret",
            type=kind,
            metadata=dict(name=name, namespace=ns),
            data={
                key: base64.b64encode(
                    v if isinstance(v, bytes) else v.encode()
                ).decode()
                for key, v in values.items()
            },
        )
        run(*k, "create", "-f", "-", data=json.dumps(obj).encode())

    def read(f):
        return (local / f).read_bytes()

    for ns, name, prefix in [
        ("identity", "keycloak-tls", "keycloak"),
        ("istio-ingress", "market-tls", "gateway"),
    ]:
        secret(
            ns,
            name,
            {"tls.crt": read(prefix + ".crt"), "tls.key": read(prefix + ".key")},
            "kubernetes.io/tls",
        )
    db = secrets.token_urlsafe(32)
    for ns in ["identity", "database"]:
        secret(ns, "db-login", dict(password=db))
    vals = {
        x: secrets.token_urlsafe(30)
        for x in [
            "admin-password",
            "admin",
            "developer",
            "user1",
            "viewer",
            "java-web-client",
            "java-admin",
            "java-service-client",
        ]
    }
    for name in ["admin", "developer", "user1", "viewer"]:
        with open(
            os.open(
                local / (name + ".password"),
                os.O_WRONLY | os.O_CREAT | os.O_EXCL,
                0o600,
            ),
            "w",
        ) as f:
            f.write(vals[name])
    secret("identity", "kc-admin", dict(password=vals["admin-password"]))
    secret("identity", "realm-login", {**vals, "ca.crt": read("ca.crt")})
    for a in apps:
        if a in vals:
            secret("demo", a + "-oidc", dict(secret=vals[a]))
        x = {"trust.p12": read("trust.p12"), "password": read("password")}
        if "mtls" in a:
            key = a.split("-")[-1] + ".p12"
            x[key] = read(key)
        secret("demo", a + "-tls", x)
    for s in ["postgresql", "istio-base", "istiod", "istio-gateway"]:
        task("install-" + s)
    task("enable-istio-injection", "--namespace", "demo")
    task("install-keycloak")
    task("install-keycloak-realm")
    ip = run(
        *k,
        "-n",
        "identity",
        "get",
        "svc",
        "keycloak",
        "-o",
        "jsonpath={.spec.clusterIP}",
    )
    (local / "host.json").write_text(json.dumps(dict(keycloakIP=ip)))
    for a in [
        "java-home",
        "java-api-server",
        "java-web-client",
        "java-admin",
        "java-mtls-server",
        "java-mtls-client",
        "java-service-client",
    ]:
        task(
            "deploy-" + a,
            "--image",
            a,
            "--values",
            str(local / "host.json"),
            "--namespace",
            "demo",
        )
    for s in ["istio-routing", "istio-security", "keda", "keda-scaling"]:
        task("install-" + s)
    print(
        "Run port-forward-service --namespace istio-ingress --service istio-ingress --port 8443 --target-port 443 and follow QUICKSTART.md."
    )
