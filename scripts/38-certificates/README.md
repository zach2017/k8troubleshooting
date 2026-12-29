# 38-certificates

Use --help from this folder. Change commands below preview only.

## create-certificate

Apply a reviewed certificate manifest. Verify its kind, namespace and name first.

```
./create-certificate.sh --context kind-demo --file resource.yaml --dry-run
create-certificate.bat --context kind-demo --file resource.yaml --dry-run
```

## create-cluster-issuer

Apply a reviewed cluster-issuer manifest. Verify its kind, namespace and name first.

```
./create-cluster-issuer.sh --context kind-demo --file resource.yaml --dry-run
create-cluster-issuer.bat --context kind-demo --file resource.yaml --dry-run
```

## create-issuer

Apply a reviewed issuer manifest. Verify its kind, namespace and name first.

```
./create-issuer.sh --context kind-demo --file resource.yaml --dry-run
create-issuer.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-certificate

Delete certificate.

```
./delete-certificate.sh --context kind-demo --name sample --dry-run
delete-certificate.bat --context kind-demo --name sample --dry-run
```

## delete-cluster-issuer

Delete cluster issuer.

```
./delete-cluster-issuer.sh --context kind-demo --name sample --dry-run
delete-cluster-issuer.bat --context kind-demo --name sample --dry-run
```

## delete-issuer

Delete issuer.

```
./delete-issuer.sh --context kind-demo --name sample --dry-run
delete-issuer.bat --context kind-demo --name sample --dry-run
```

## describe-certificate

Describe certificate.

```
./describe-certificate.sh --name sample
describe-certificate.bat --name sample
```

## describe-cluster-issuer

Describe cluster issuer.

```
./describe-cluster-issuer.sh --name sample
describe-cluster-issuer.bat --name sample
```

## describe-issuer

Describe issuer.

```
./describe-issuer.sh --name sample
describe-issuer.bat --name sample
```

## get-cert-manager-errors

Get cert manager errors.

```
./get-cert-manager-errors.sh
get-cert-manager-errors.bat
```

## get-cert-manager-logs

Get cert manager logs.

```
./get-cert-manager-logs.sh
get-cert-manager-logs.bat
```

## get-cert-manager-pods

Get cert manager pods.

```
./get-cert-manager-pods.sh
get-cert-manager-pods.bat
```

## get-cert-manager-service

Get cert manager service.

```
./get-cert-manager-service.sh
get-cert-manager-service.bat
```

## get-cert-manager-status

Get cert manager status.

```
./get-cert-manager-status.sh
get-cert-manager-status.bat
```

## get-certificates

Get certificates.

```
./get-certificates.sh
get-certificates.bat
```

## get-cluster-issuers

Get cluster issuers.

```
./get-cluster-issuers.sh
get-cluster-issuers.bat
```

## get-issuers

Get issuers.

```
./get-issuers.sh
get-issuers.bat
```

## install-cert-manager

Manage cert-manager using Helm. Inspect existing releases and managed add-ons first.

```
./install-cert-manager.sh --context kind-demo --timeout 300 --dry-run
install-cert-manager.bat --context kind-demo --timeout 300 --dry-run
```

## port-forward-cert-manager

Port forward cert manager.

```
./port-forward-cert-manager.sh --port 8080 --target-port 8080
port-forward-cert-manager.bat --port 8080 --target-port 8080
```

## uninstall-cert-manager

Uninstall cert manager.

```
./uninstall-cert-manager.sh --context kind-demo --dry-run
uninstall-cert-manager.bat --context kind-demo --dry-run
```

## upgrade-cert-manager

Manage cert-manager using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-cert-manager.sh --context kind-demo --timeout 300 --dry-run
upgrade-cert-manager.bat --context kind-demo --timeout 300 --dry-run
```
