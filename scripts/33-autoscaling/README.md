# 33-autoscaling

Use --help from this folder. Change commands below preview only.

## create-hpa

Apply a reviewed hpa manifest. Verify its kind, namespace and name first.

```
./create-hpa.sh --context kind-demo --file resource.yaml --dry-run
create-hpa.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-hpa

Delete hpa.

```
./delete-hpa.sh --context kind-demo --name sample --dry-run
delete-hpa.bat --context kind-demo --name sample --dry-run
```

## describe-hpa

Describe hpa.

```
./describe-hpa.sh --name sample
describe-hpa.bat --name sample
```

## get-hpa

Get hpa.

```
./get-hpa.sh
get-hpa.bat
```

## get-resource-metrics

Get resource metrics.

```
./get-resource-metrics.sh
get-resource-metrics.bat
```

## watch-hpa

Watch hpa.

```
./watch-hpa.sh
watch-hpa.bat
```

## watch-replica-count

Watch replica count.

```
./watch-replica-count.sh --deployment java-api-server
watch-replica-count.bat --deployment java-api-server
```
