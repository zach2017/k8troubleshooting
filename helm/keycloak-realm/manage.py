"""Reconcile lab objects by exact name. Passwords are only used when creating users."""

import json, ssl, urllib.request as req, urllib.parse as enc, urllib.error, time, os, sys
from pathlib import Path

base = os.getenv("KC_URL", "https://keycloak.identity.svc:8443")
folder = Path(os.getenv("KC_CONFIG", "/secrets"))
ctx = ssl.create_default_context(cafile=str(folder / "ca.crt"))
realm = os.getenv("KC_REALM", "demorealm")
token = ""


def secret(k):
    return (folder / k).read_text().strip()


def call(path, body=None, method=None):
    headers = {"Authorization": "Bearer " + token} if token else {}
    if isinstance(body, dict) or isinstance(body, list):
        body = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    for i in range(6):
        try:
            with req.urlopen(
                req.Request(base + path, body, headers, method=method),
                context=ctx,
                timeout=12,
            ) as r:
                data = r.read()
                return json.loads(data) if data else None
        except req.HTTPError as e:
            if e.code == 404 and body is None and method is None:
                return None
            if e.code not in [502, 503, 504] or i == 5:
                raise
        except req.URLError:
            if i == 5:
                raise
        time.sleep(3)


def login():
    global token
    token = call(
        "/realms/master/protocol/openid-connect/token",
        enc.urlencode(
            dict(
                client_id="admin-cli",
                username="bootstrap",
                password=secret("admin-password"),
                grant_type="password",
            )
        ).encode(),
    )["access_token"]


def api(s, *args):
    return call("/admin/realms/" + realm + s, *args)


def find(kind, field, v):
    return next(
        (
            x
            for x in api(
                "/"
                + kind
                + "?"
                + enc.urlencode(
                    {field if field != "name" else "search": v, "exact": "true"}
                )
            )
            if x[field] == v
        ),
        None,
    )


def ensure(kind, field, v, attrs):
    x = find(kind, field, v)
    if not x:
        api("/" + kind, {field: v, **attrs})
        x = find(kind, field, v)
    return x


def assign(path, roles):
    existing = [r["name"] for r in api(path + "/role-mappings/realm")]
    missing = [api("/roles/" + r) for r in roles if r not in existing]
    if missing:
        api(path + "/role-mappings/realm", missing)


def configure():
    if not api(""):
        call(
            "/admin/realms",
            dict(
                realm=realm, enabled=True, displayName="Market Lab", sslRequired="all"
            ),
        )
    for r in [
        "admin",
        "developer",
        "user",
        "viewer",
        "service-reader",
        "service-writer",
    ]:
        if not api("/roles/" + r):
            api("/roles", dict(name=r))
    for user, group, roles in [
        ("admin", "administrators", ["admin", "developer", "user"]),
        ("developer", "developers", ["developer", "user"]),
        ("user1", "users", ["user"]),
        ("viewer", "viewers", ["viewer"]),
    ]:
        g = ensure("groups", "name", group, {})
        assign("/groups/" + g["id"], roles)
        u = ensure(
            "users",
            "username",
            user,
            dict(
                enabled=True,
                firstName=user,
                lastName="Lab",
                email=user + "@example.org",
                emailVerified=True,
                credentials=[
                    dict(type="password", temporary=False, value=secret(user))
                ],
            ),
        )
        api("/users/" + u["id"] + "/groups/" + g["id"], b"", "PUT")
    for name, host in [
        ("java-api-server", ""),
        ("java-web-client", "app"),
        ("java-admin", "admin"),
        ("java-service-client", ""),
    ]:
        service = name == "java-service-client"
        origin = "https://" + host + ".demo.local:8443"
        attrs = dict(
            enabled=True,
            protocol="openid-connect",
            publicClient=False,
            serviceAccountsEnabled=service,
            standardFlowEnabled=bool(host),
            directAccessGrantsEnabled=False,
            implicitFlowEnabled=False,
        )
        if host:
            attrs.update(
                redirectUris=[origin + "/login/oauth2/code/kc"],
                webOrigins=[origin],
                attributes={
                    "pkce.code.challenge.method": "S256",
                    "post.logout.redirect.uris": origin + "/",
                },
            )
        new = attrs.copy()
        if service or host:
            new["secret"] = secret(name)
        c = ensure("clients", "clientId", name, new)
        path = "/clients/" + c["id"]
        api(path, dict(clientId=name, **attrs), "PUT")
        if service:
            assign(
                "/users/" + api(path + "/service-account-user")["id"],
                ["service-reader"],
            )
        if not host and not service:
            continue
        models = path + "/protocol-mappers/models"
        for key, mapper, extra in [
            ("audience", "audience", {"included.client.audience": "java-api-server"}),
            (
                "roles",
                "usermodel-realm-role",
                {
                    "claim.name": "roles",
                    "jsonType.label": "String",
                    "multivalued": "true",
                },
            ),
            (
                "groups",
                "group-membership",
                {"claim.name": "groups", "full.path": "false"},
            ),
        ]:
            v = dict(
                name="lab-" + key,
                protocol="openid-connect",
                protocolMapper="oidc-" + mapper + "-mapper",
                config={
                    "access.token.claim": "true",
                    "id.token.claim": "true",
                    **extra,
                },
            )
            old = next((m for m in api(models) if m["name"] == v["name"]), None)
            if old:
                api(models + "/" + old["id"], dict(v, id=old["id"]), "PUT")
            else:
                api(models, v)
    print("Realm configured", realm)


if __name__ == "__main__":
    login()
    if len(sys.argv) == 1:
        configure()
    else:
        op = sys.argv[1]
        v = sys.argv[2] if len(sys.argv) > 2 else ""
        if op == "realms":
            print(json.dumps([r["realm"] for r in call("/admin/realms")]))
        elif op in ["roles", "groups", "clients", "users"]:
            print(
                json.dumps(
                    [
                        x.get("name") or x.get("username") or x.get("clientId")
                        for x in api("/" + op)
                    ]
                )
            )
        elif op == "role":
            api("/roles", dict(name=v))
        elif op == "group":
            ensure("groups", "name", v, {})
        elif op in ["enable", "disable", "logout"]:
            u = find("users", "username", v)
            if not u:
                sys.exit("User missing")
            p = "/users/" + u["id"]
            if op == "logout":
                api(p + "/logout", b"", "POST")
            else:
                api(p, dict(enabled=op == "enable"), "PUT")
