import os, sys, shutil, json, secrets, subprocess, tempfile, platform
from pathlib import Path


def action(n, cmd, d, invoke, emit, fail):
    tool = cmd[0]
    root = Path(d["root"])
    ns = d["namespace"]

    def run(c, data=None, check=True):
        return invoke(c, d, data, check).stdout.decode()

    k = (
        ["kubectl"]
        + (["--context", d["context"]] if d.get("context") else [])
        + ["-n", ns]
    )

    def resource(t):
        return json.loads(run(k + ["get", t, "-o", "json"]))

    if tool == "@db":
        from archive import database

        try:
            database(d, n.startswith("restore"), fail)
        except subprocess.SubprocessError:
            fail("Database operation failed. Do not use partial files.", 1)
    elif tool == "@build":
        for p in sorted((root / "applications").glob("java-*")):
            print(p.name, flush=True)
            invoke(["mvn", "-B", "-f", str(p / "pom.xml"), "verify"], d, stream=True)
    elif tool == "@help":
        from cli import TASKS, parser

        if cmd[1] not in TASKS:
            fail("Unknown task")
        parser(cmd[1]).print_help()
    elif tool in ["@charts", "@images"]:
        from cli import TASKS
        import re

        if tool == "@charts":
            emit(
                [
                    " ".join(t["cmd"])
                    for name, t in TASKS.items()
                    if name.startswith("install-") and t["cmd"][0] == "h"
                ],
                d,
            )
        else:
            images = set()
            for p in (root / "applications").glob("java-*"):
                images.add(p.name + ":1.0.0")
                images.update(
                    re.findall(
                        "^FROM ([^ ]+?)(?: |$)", (p / "Dockerfile").read_text(), re.M
                    )
                )
            for p in (root / "helm").glob("*/values.yaml"):
                images.update(
                    re.findall("^(?:image|broker|worker): (.+)", p.read_text(), re.M)
                )
            emit(sorted(images), d)
    elif tool == "@index":
        tasks = json.loads((root / "config/tasks.json").read_text())
        emit([x for x in sorted(tasks) if len(cmd) == 1 or cmd[1] in x], d)
    elif tool == "@profile":
        emit(
            {
                key: v
                for key, v in d.items()
                if key
                in ["namespace", "profile", "context", "cluster", "timeout", "registry"]
            },
            d,
        )
    elif tool == "@tools":
        found = {
            s: shutil.which(s)
            for s in "kubectl helm docker kind java mvn az kubelogin istioctl openssl keytool curl".split()
        }
        emit(dict(system=platform.platform(), commands=found), d)
        if not all(found[x] for x in ["kubectl", "helm"]):
            fail("Core tools missing", 3)
    elif tool == "@report":
        summary = {}
        bad = []
        unknown = []
        for t in cmd[1:]:
            args = k + ["get", t, "-o", "json"]
            if n in [
                "diagnose-cluster",
                "generate-cluster-health-report",
                "generate-full-platform-report",
                "verify-complete-demo",
            ] and t not in ["nodes", "namespaces", "pv"]:
                args += ["-A"]
            r = invoke(args, d, check=False)
            if r.returncode:
                unknown.append(t)
                continue
            obj = json.loads(r.stdout)
            rows = []
            for x in obj.get("items", [obj]):
                m = x["metadata"]
                s = x.get("status", {})
                ident = m.get("namespace", "") + "/" + m["name"]
                state = s.get("phase", "visible")
                row = dict(resource=ident)
                problem = False
                if x["kind"] in ["Node", "Pod"]:
                    ready = any(
                        c["type"] == "Ready" and c["status"] == "True"
                        for c in s.get("conditions", [])
                    )
                    row.update(
                        ready=ready,
                        restarts=sum(
                            c.get("restartCount", 0)
                            for c in s.get("containerStatuses", [])
                        ),
                    )
                    problem = not ready and state != "Succeeded"
                if x["kind"] == "Deployment":
                    row.update(
                        ready=s.get("availableReplicas", 0),
                        desired=x["spec"].get("replicas", 1),
                    )
                    problem = row["ready"] < row["desired"]
                if t == "events":
                    if x.get("type") != "Warning":
                        continue
                    state = x.get("reason")
                    row["object"] = x.get("involvedObject", {}).get("name")
                if t == "pvc":
                    problem = state != "Bound"
                if problem:
                    bad.append(ident)
                rows.append(dict(**row, state=state))
            summary[t] = dict(count=len(rows), resources=rows)
        emit(
            dict(
                context=d.get("context", "current"),
                namespace=ns,
                unavailable=unknown,
                unhealthy=bad,
                checks=summary,
            ),
            d,
        )
        if bad or unknown:
            raise SystemExit(15 if bad else 19)
    elif tool == "@audit":
        rows = []
        for x in resource("svc" if cmd[1] == "public-services" else "pods")["items"]:
            s = x["spec"]
            cs = s.get("containers", []) + s.get("initContainers", [])
            checks = {
                "privileged-pods": any(
                    c.get("securityContext", {}).get("privileged") for c in cs
                ),
                "root-containers": any(
                    c.get("securityContext", {}).get(
                        "runAsUser", s.get("securityContext", {}).get("runAsUser")
                    )
                    == 0
                    for c in cs
                ),
                "host-network-pods": s.get("hostNetwork"),
                "host-path-volumes": any("hostPath" in v for v in s.get("volumes", [])),
                "pods-without-limits": any(
                    not c.get("resources", {}).get("limits") for c in cs
                ),
                "pods-without-probes": any(
                    "readinessProbe" not in c for c in s.get("containers", [])
                ),
                "public-services": s.get("type") in ["LoadBalancer", "NodePort"]
                or s.get("externalIPs"),
            }
            if checks[cmd[1]]:
                rows.append(x["metadata"]["name"])
        emit(rows, d)
    elif tool == "@backup":
        x = resource(cmd[1] + "/" + cmd[2])
        x.pop("status", None)
        m = x["metadata"]
        for key in [
            "uid",
            "resourceVersion",
            "generation",
            "creationTimestamp",
            "managedFields",
            "ownerReferences",
            "finalizers",
        ]:
            m.pop(key, None)
        m.get("annotations", {}).pop(
            "kubectl.kubernetes.io/last-applied-configuration", None
        )
        if cmd[1] == "service":
            s = x["spec"]
            if s.get("clusterIP") != "None":
                for key in [
                    "clusterIP",
                    "clusterIPs",
                    "ipFamilies",
                    "healthCheckNodePort",
                ]:
                    s.pop(key, None)
            for p in s.get("ports", []):
                p.pop("nodePort", None)
        emit(x, d)
    elif tool == "@restore":
        x = json.loads(Path(cmd[2]).read_text())
        if x["kind"].lower() != cmd[1]:
            fail("Wrong backup type")
        x["metadata"]["namespace"] = ns
        emit(run(k + ["apply", "-f", "-"], json.dumps(x).encode()), d)
    elif tool == "@peer":
        x = dict(
            apiVersion="security.istio.io/v1",
            kind="PeerAuthentication",
            metadata=dict(name="default"),
            spec=dict(mtls=dict(mode=cmd[1])),
        )
        emit(run(k + ["apply", "-f", "-"], json.dumps(x).encode()), d)
    elif tool == "@tls":
        out = Path("lab-tls").absolute()
        out.mkdir(mode=0o700)
        if os.name != "nt":
            os.umask(0o077)
        os.chdir(out)
        os.environ["TLS_PASSWORD"] = secrets.token_urlsafe(28)
        Path("password").write_text(os.environ["TLS_PASSWORD"])
        run(
            "openssl req -x509 -newkey rsa:3072 -nodes -sha256 -days 30 -keyout ca.key -out ca.crt -subj /CN=Market-Lab-CA -addext basicConstraints=critical,CA:TRUE".split()
        )
        for name in ["client", "server", "gateway", "keycloak"]:
            cn = {
                "client": "java-mtls-client",
                "server": "java-mtls-server",
                "gateway": "app.demo.local",
                "keycloak": "keycloak.demo.local",
            }[name]
            san = {
                "client": "DNS:java-mtls-client",
                "server": "DNS:java-mtls-server,DNS:java-mtls-server.demo.svc,DNS:localhost,IP:127.0.0.1",
                "gateway": "DNS:*.demo.local",
                "keycloak": "DNS:keycloak.demo.local,DNS:keycloak.identity.svc,DNS:keycloak",
            }[name]
            Path("ext").write_text(
                "basicConstraints=CA:FALSE\nsubjectAltName="
                + san
                + "\nextendedKeyUsage="
                + ("clientAuth" if name == "client" else "serverAuth")
                + "\n"
            )
            run(
                f"openssl req -new -newkey rsa:2048 -nodes -keyout {name}.key -out {name}.csr -subj /CN={cn}".split()
            )
            run(
                f"openssl x509 -req -in {name}.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 14 -sha256 -extfile ext -out {name}.crt".split()
            )
            if name in ["client", "server"]:
                run(
                    f"openssl pkcs12 -export -inkey {name}.key -in {name}.crt -certfile ca.crt -out {name}.p12 -passout env:TLS_PASSWORD".split()
                )
        run(
            "keytool -importcert -noprompt -alias market -file ca.crt -keystore trust.p12 -storetype PKCS12 -storepass:env TLS_PASSWORD".split()
        )
        emit(str(out), d)
    elif tool == "@queue":
        password = secrets.token_urlsafe(28)
        x = dict(
            apiVersion="v1",
            kind="Secret",
            metadata=dict(name="queue-login"),
            stringData=dict(
                password=password,
                host=f"amqp://market:{password}@broker.{ns}.svc:5672/",
            ),
        )
        emit(run(k + ["create", "-f", "-"], json.dumps(x).encode()), d)
    elif tool == "@mesh":
        tests = {}
        for pod in ["test-mesh", "test-nonmesh"]:
            if (n == "test-mtls-success" and pod == "test-nonmesh") or (
                n == "test-mtls-rejection" and pod == "test-mesh"
            ):
                continue
            x = resource("pod/" + pod)
            if ("istio-proxy" in [c["name"] for c in x["spec"]["containers"]]) != (
                pod == "test-mesh"
            ):
                fail("Test pod injection mismatch", 8)
            r = invoke(
                k
                + [
                    "exec",
                    pod,
                    "-c",
                    pod,
                    "--",
                    "curl",
                    "-fsS",
                    "--max-time",
                    "8",
                    "http://java-home:8080/",
                ],
                d,
                check=False,
            )
            tests[pod] = (
                r.returncode == 0
                if pod == "test-mesh"
                else r.returncode in [35, 52, 56]
            )
        emit(tests, d)
        if not all(tests.values()):
            fail("Unexpected result. Check routes, sidecars and policies.", 15)
    elif tool == "@demo":
        from demo import deploy

        deploy(root, d, invoke, fail)
    else:
        fail("Unrecognized task", 16)
