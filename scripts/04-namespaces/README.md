# 04-namespaces

Use --help from this folder. Change commands below preview only.

## check-istio-injection

Check istio injection.

```
./check-istio-injection.sh --namespace demo
check-istio-injection.bat --namespace demo
```

## check-sidecar-injection

Check istio injection.

```
./check-sidecar-injection.sh --namespace demo
check-sidecar-injection.bat --namespace demo
```

## create-namespace

Create namespace.

```
./create-namespace.sh --context kind-demo --namespace demo --dry-run
create-namespace.bat --context kind-demo --namespace demo --dry-run
```

## delete-namespace

Delete namespace.

```
./delete-namespace.sh --context kind-demo --namespace demo --dry-run
delete-namespace.bat --context kind-demo --namespace demo --dry-run
```

## describe-namespace

Describe namespace.

```
./describe-namespace.sh --namespace demo
describe-namespace.bat --namespace demo
```

## disable-istio-injection

Disable istio injection.

```
./disable-istio-injection.sh --context kind-demo --namespace demo --dry-run
disable-istio-injection.bat --context kind-demo --namespace demo --dry-run
```

## enable-istio-injection

Enable istio injection.

```
./enable-istio-injection.sh --context kind-demo --namespace demo --dry-run
enable-istio-injection.bat --context kind-demo --namespace demo --dry-run
```

## get-namespace-errors

Get namespace errors.

```
./get-namespace-errors.sh
get-namespace-errors.bat
```

## get-namespace-events

Get namespace events.

```
./get-namespace-events.sh
get-namespace-events.bat
```

## get-namespace-quota

Get namespace quota.

```
./get-namespace-quota.sh
get-namespace-quota.bat
```

## get-namespace-resources

Get namespace resources.

```
./get-namespace-resources.sh
get-namespace-resources.bat
```

## get-namespace-status

Get namespace status.

```
./get-namespace-status.sh --namespace demo
get-namespace-status.bat --namespace demo
```

## get-namespace-usage

Get namespace usage.

```
./get-namespace-usage.sh
get-namespace-usage.bat
```

## label-namespace

Label namespace.

```
./label-namespace.sh --context kind-demo --label team=lab --namespace demo --dry-run
label-namespace.bat --context kind-demo --label team=lab --namespace demo --dry-run
```

## list-namespaces

List namespaces.

```
./list-namespaces.sh
list-namespaces.bat
```

## remove-namespace-label

Remove namespace label.

```
./remove-namespace-label.sh --context kind-demo --key example --namespace demo --dry-run
remove-namespace-label.bat --context kind-demo --key example --namespace demo --dry-run
```

## switch-namespace

Switch namespace.

```
./switch-namespace.sh --context kind-demo --namespace demo --dry-run
switch-namespace.bat --context kind-demo --namespace demo --dry-run
```
