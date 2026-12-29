# 36-kiali

Use --help from this folder. Change commands below preview only.

## get-kiali-errors

Get kiali errors.

```
./get-kiali-errors.sh
get-kiali-errors.bat
```

## get-kiali-logs

Get kiali logs.

```
./get-kiali-logs.sh
get-kiali-logs.bat
```

## get-kiali-pods

Get kiali pods.

```
./get-kiali-pods.sh
get-kiali-pods.bat
```

## get-kiali-service

Get kiali service.

```
./get-kiali-service.sh
get-kiali-service.bat
```

## get-kiali-status

Get kiali status.

```
./get-kiali-status.sh
get-kiali-status.bat
```

## install-kiali

Manage kiali using Helm. Inspect existing releases and managed add-ons first.

```
./install-kiali.sh --context kind-demo --timeout 300 --dry-run
install-kiali.bat --context kind-demo --timeout 300 --dry-run
```

## port-forward-kiali

Port forward kiali.

```
./port-forward-kiali.sh --port 8080 --target-port 8080
port-forward-kiali.bat --port 8080 --target-port 8080
```

## uninstall-kiali

Uninstall kiali.

```
./uninstall-kiali.sh --context kind-demo --dry-run
uninstall-kiali.bat --context kind-demo --dry-run
```

## upgrade-kiali

Manage kiali using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-kiali.sh --context kind-demo --timeout 300 --dry-run
upgrade-kiali.bat --context kind-demo --timeout 300 --dry-run
```
