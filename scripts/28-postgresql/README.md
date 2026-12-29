# 28-postgresql

Use --help from this folder. Change commands below preview only.

## check-postgresql-readiness

Check postgresql readiness.

```
./check-postgresql-readiness.sh
check-postgresql-readiness.bat
```

## get-postgresql-connections

Get postgresql connections.

```
./get-postgresql-connections.sh
get-postgresql-connections.bat
```

## get-postgresql-errors

Get postgresql errors.

```
./get-postgresql-errors.sh
get-postgresql-errors.bat
```

## get-postgresql-logs

Get postgresql logs.

```
./get-postgresql-logs.sh
get-postgresql-logs.bat
```

## get-postgresql-pods

Get postgresql pods.

```
./get-postgresql-pods.sh
get-postgresql-pods.bat
```

## get-postgresql-service

Get postgresql service.

```
./get-postgresql-service.sh
get-postgresql-service.bat
```

## get-postgresql-status

Get postgresql status.

```
./get-postgresql-status.sh
get-postgresql-status.bat
```

## get-postgresql-storage

Get postgresql storage.

```
./get-postgresql-storage.sh
get-postgresql-storage.bat
```

## install-postgresql

Manage postgresql using Helm. Inspect existing releases and managed add-ons first.

```
./install-postgresql.sh --context kind-demo --timeout 300 --dry-run
install-postgresql.bat --context kind-demo --timeout 300 --dry-run
```

## list-postgresql-databases

List postgresql databases.

```
./list-postgresql-databases.sh
list-postgresql-databases.bat
```

## port-forward-postgresql

Port forward postgresql.

```
./port-forward-postgresql.sh --port 8080
port-forward-postgresql.bat --port 8080
```

## uninstall-postgresql

Uninstall postgresql.

```
./uninstall-postgresql.sh --context kind-demo --dry-run
uninstall-postgresql.bat --context kind-demo --dry-run
```

## upgrade-postgresql

Manage postgresql using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-postgresql.sh --context kind-demo --timeout 300 --dry-run
upgrade-postgresql.bat --context kind-demo --timeout 300 --dry-run
```
