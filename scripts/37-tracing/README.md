# 37-tracing

Use --help from this folder. Change commands below preview only.

## install-opentelemetry

Manage opentelemetry using Helm. Inspect existing releases and managed add-ons first.

```
./install-opentelemetry.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
install-opentelemetry.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```

## uninstall-opentelemetry

Uninstall opentelemetry.

```
./uninstall-opentelemetry.sh --context kind-demo --dry-run
uninstall-opentelemetry.bat --context kind-demo --dry-run
```

## upgrade-opentelemetry

Manage opentelemetry using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-opentelemetry.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
upgrade-opentelemetry.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```
