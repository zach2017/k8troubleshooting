# 34-prometheus

Use --help from this folder. Change commands below preview only.

## create-service-monitor

Apply a reviewed service-monitor manifest. Verify its kind, namespace and name first.

```
./create-service-monitor.sh --context kind-demo --file resource.yaml --dry-run
create-service-monitor.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-service-monitor

Delete service monitor.

```
./delete-service-monitor.sh --context kind-demo --name sample --dry-run
delete-service-monitor.bat --context kind-demo --name sample --dry-run
```

## describe-service-monitor

Describe service monitor.

```
./describe-service-monitor.sh --name sample
describe-service-monitor.bat --name sample
```

## get-pod-monitors

Get pod monitors.

```
./get-pod-monitors.sh
get-pod-monitors.bat
```

## get-prometheus-alerts

Get prometheus alerts.

```
./get-prometheus-alerts.sh --prometheus http://127.0.0.1:9090
get-prometheus-alerts.bat --prometheus http://127.0.0.1:9090
```

## get-prometheus-metrics

Get prometheus metrics.

```
./get-prometheus-metrics.sh --prometheus http://127.0.0.1:9090
get-prometheus-metrics.bat --prometheus http://127.0.0.1:9090
```

## get-prometheus-rules

Get prometheus rules.

```
./get-prometheus-rules.sh --prometheus http://127.0.0.1:9090
get-prometheus-rules.bat --prometheus http://127.0.0.1:9090
```

## get-prometheus-status

Get prometheus status.

```
./get-prometheus-status.sh
get-prometheus-status.bat
```

## get-prometheus-targets

Get prometheus targets.

```
./get-prometheus-targets.sh --prometheus http://127.0.0.1:9090
get-prometheus-targets.bat --prometheus http://127.0.0.1:9090
```

## get-service-monitors

Get service monitors.

```
./get-service-monitors.sh
get-service-monitors.bat
```

## install-java-monitor

Install java monitor.

```
./install-java-monitor.sh --context kind-demo --dry-run
install-java-monitor.bat --context kind-demo --dry-run
```

## install-prometheus

Manage prometheus using Helm. Inspect existing releases and managed add-ons first.

```
./install-prometheus.sh --context kind-demo --timeout 300 --dry-run
install-prometheus.bat --context kind-demo --timeout 300 --dry-run
```

## port-forward-prometheus

Port forward prometheus.

```
./port-forward-prometheus.sh --port 8080
port-forward-prometheus.bat --port 8080
```

## query-prometheus

Query prometheus.

```
./query-prometheus.sh --prometheus http://127.0.0.1:9090 --query up
query-prometheus.bat --prometheus http://127.0.0.1:9090 --query up
```

## query-prometheus-range

Query prometheus range.

```
./query-prometheus-range.sh --end example --prometheus http://127.0.0.1:9090 --query up --start example --step 30s
query-prometheus-range.bat --end example --prometheus http://127.0.0.1:9090 --query up --start example --step 30s
```

## uninstall-prometheus

Uninstall prometheus.

```
./uninstall-prometheus.sh --context kind-demo --dry-run
uninstall-prometheus.bat --context kind-demo --dry-run
```

## upgrade-prometheus

Manage prometheus using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-prometheus.sh --context kind-demo --timeout 300 --dry-run
upgrade-prometheus.bat --context kind-demo --timeout 300 --dry-run
```
