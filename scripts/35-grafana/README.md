# 35-grafana

Use --help from this folder. Change commands below preview only.

## get-grafana-errors

Get grafana errors.

```
./get-grafana-errors.sh
get-grafana-errors.bat
```

## get-grafana-logs

Get grafana logs.

```
./get-grafana-logs.sh
get-grafana-logs.bat
```

## get-grafana-pods

Get grafana pods.

```
./get-grafana-pods.sh
get-grafana-pods.bat
```

## get-grafana-service

Get grafana service.

```
./get-grafana-service.sh
get-grafana-service.bat
```

## get-grafana-status

Get grafana status.

```
./get-grafana-status.sh
get-grafana-status.bat
```

## install-grafana

Manage grafana using Helm. Inspect existing releases and managed add-ons first.

```
./install-grafana.sh --context kind-demo --timeout 300 --dry-run
install-grafana.bat --context kind-demo --timeout 300 --dry-run
```

## port-forward-grafana

Port forward grafana.

```
./port-forward-grafana.sh --port 8080 --target-port 8080
port-forward-grafana.bat --port 8080 --target-port 8080
```

## uninstall-grafana

Uninstall grafana.

```
./uninstall-grafana.sh --context kind-demo --dry-run
uninstall-grafana.bat --context kind-demo --dry-run
```

## upgrade-grafana

Manage grafana using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-grafana.sh --context kind-demo --timeout 300 --dry-run
upgrade-grafana.bat --context kind-demo --timeout 300 --dry-run
```
