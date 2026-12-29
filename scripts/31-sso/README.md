# 31-sso

Use --help from this folder. Change commands below preview only.

## check-jwks

Check jwks.

```
./check-jwks.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
check-jwks.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## check-oidc-discovery

Check oidc discovery.

```
./check-oidc-discovery.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
check-oidc-discovery.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## install-oauth2-proxy

Manage oauth2-proxy using Helm. Inspect existing releases and managed add-ons first.

```
./install-oauth2-proxy.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
install-oauth2-proxy.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```

## test-api-authentication

Test api authentication.

```
./test-api-authentication.sh --ca example
test-api-authentication.bat --ca example
```

## test-protected-page

Test protected page.

```
./test-protected-page.sh --ca example
test-protected-page.bat --ca example
```

## test-public-home

Test public home.

```
./test-public-home.sh --ca example
test-public-home.bat --ca example
```

## uninstall-oauth2-proxy

Uninstall oauth2 proxy.

```
./uninstall-oauth2-proxy.sh --context kind-demo --dry-run
uninstall-oauth2-proxy.bat --context kind-demo --dry-run
```

## upgrade-oauth2-proxy

Manage oauth2-proxy using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-oauth2-proxy.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
upgrade-oauth2-proxy.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```
