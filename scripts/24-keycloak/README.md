# 24-keycloak

Use --help from this folder. Change commands below preview only.

## check-keycloak-discovery

Check keycloak discovery.

```
./check-keycloak-discovery.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
check-keycloak-discovery.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## check-keycloak-jwks

Check keycloak jwks.

```
./check-keycloak-jwks.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
check-keycloak-jwks.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## get-keycloak-errors

Inspect the identity namespace, including other workloads sharing it.

```
./get-keycloak-errors.sh
get-keycloak-errors.bat
```

## get-keycloak-logs

Get keycloak logs.

```
./get-keycloak-logs.sh
get-keycloak-logs.bat
```

## get-keycloak-pods

Inspect the identity namespace, including other workloads sharing it.

```
./get-keycloak-pods.sh
get-keycloak-pods.bat
```

## get-keycloak-service

Get keycloak service.

```
./get-keycloak-service.sh
get-keycloak-service.bat
```

## get-keycloak-status

Get keycloak status.

```
./get-keycloak-status.sh
get-keycloak-status.bat
```

## install-keycloak

Manage keycloak using Helm. Inspect existing releases and managed add-ons first.

```
./install-keycloak.sh --context kind-demo --timeout 300 --dry-run
install-keycloak.bat --context kind-demo --timeout 300 --dry-run
```

## port-forward-keycloak

Port forward keycloak.

```
./port-forward-keycloak.sh --port 8080 --target-port 8080
port-forward-keycloak.bat --port 8080 --target-port 8080
```

## restart-keycloak

Restart keycloak.

```
./restart-keycloak.sh --context kind-demo --dry-run
restart-keycloak.bat --context kind-demo --dry-run
```

## scale-keycloak

Scale keycloak.

```
./scale-keycloak.sh --context kind-demo --replicas 1 --dry-run
scale-keycloak.bat --context kind-demo --replicas 1 --dry-run
```

## uninstall-keycloak

Uninstall keycloak.

```
./uninstall-keycloak.sh --context kind-demo --dry-run
uninstall-keycloak.bat --context kind-demo --dry-run
```

## upgrade-keycloak

Manage keycloak using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-keycloak.sh --context kind-demo --timeout 300 --dry-run
upgrade-keycloak.bat --context kind-demo --timeout 300 --dry-run
```
