# 48-optional-components

Use --help from this folder. Change commands below preview only.

## install-metrics-server

Manage metrics-server using Helm. Inspect existing releases and managed add-ons first.

```
./install-metrics-server.sh --context kind-demo --timeout 300 --dry-run
install-metrics-server.bat --context kind-demo --timeout 300 --dry-run
```

## uninstall-metrics-server

Uninstall metrics server.

```
./uninstall-metrics-server.sh --context kind-demo --dry-run
uninstall-metrics-server.bat --context kind-demo --dry-run
```

## upgrade-metrics-server

Manage metrics-server using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-metrics-server.sh --context kind-demo --timeout 300 --dry-run
upgrade-metrics-server.bat --context kind-demo --timeout 300 --dry-run
```
