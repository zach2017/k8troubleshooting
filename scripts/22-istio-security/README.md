# 22-istio-security

Use --help from this folder. Change commands below preview only.

## create-authorization-policy

Apply a reviewed authorization-policy manifest. Verify its kind, namespace and name first.

```
./create-authorization-policy.sh --context kind-demo --file resource.yaml --dry-run
create-authorization-policy.bat --context kind-demo --file resource.yaml --dry-run
```

## create-peer-authentication

Apply a reviewed peer-authentication manifest. Verify its kind, namespace and name first.

```
./create-peer-authentication.sh --context kind-demo --file resource.yaml --dry-run
create-peer-authentication.bat --context kind-demo --file resource.yaml --dry-run
```

## create-request-authentication

Apply a reviewed request-authentication manifest. Verify its kind, namespace and name first.

```
./create-request-authentication.sh --context kind-demo --file resource.yaml --dry-run
create-request-authentication.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-authorization-policy

Delete authorization policy.

```
./delete-authorization-policy.sh --context kind-demo --name sample --dry-run
delete-authorization-policy.bat --context kind-demo --name sample --dry-run
```

## delete-peer-authentication

Delete peer authentication.

```
./delete-peer-authentication.sh --context kind-demo --name sample --dry-run
delete-peer-authentication.bat --context kind-demo --name sample --dry-run
```

## delete-request-authentication

Delete request authentication.

```
./delete-request-authentication.sh --context kind-demo --name sample --dry-run
delete-request-authentication.bat --context kind-demo --name sample --dry-run
```

## describe-authorization-policy

Describe authorization policy.

```
./describe-authorization-policy.sh --name sample
describe-authorization-policy.bat --name sample
```

## describe-peer-authentication

Describe peer authentication.

```
./describe-peer-authentication.sh --name sample
describe-peer-authentication.bat --name sample
```

## describe-request-authentication

Describe request authentication.

```
./describe-request-authentication.sh --name sample
describe-request-authentication.bat --name sample
```

## get-authorization-policies

Get authorization policies.

```
./get-authorization-policies.sh
get-authorization-policies.bat
```

## get-peer-authentication

Get peer authentication.

```
./get-peer-authentication.sh
get-peer-authentication.bat
```

## get-request-authentication

Get request authentication.

```
./get-request-authentication.sh
get-request-authentication.bat
```

## install-istio-security

Manage istio-security using Helm. Inspect existing releases and managed add-ons first.

```
./install-istio-security.sh --context kind-demo --timeout 300 --dry-run
install-istio-security.bat --context kind-demo --timeout 300 --dry-run
```

## uninstall-istio-security

Uninstall istio security.

```
./uninstall-istio-security.sh --context kind-demo --dry-run
uninstall-istio-security.bat --context kind-demo --dry-run
```

## upgrade-istio-security

Manage istio-security using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-istio-security.sh --context kind-demo --timeout 300 --dry-run
upgrade-istio-security.bat --context kind-demo --timeout 300 --dry-run
```
