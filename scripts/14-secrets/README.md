# 14-secrets

Use --help from this folder. Change commands below preview only.

## check-secret-exists

Check secret exists.

```
./check-secret-exists.sh --name sample
check-secret-exists.bat --name sample
```

## create-secret-from-env

Create secret from env.

```
./create-secret-from-env.sh --context kind-demo --file resource.yaml --name sample --dry-run
create-secret-from-env.bat --context kind-demo --file resource.yaml --name sample --dry-run
```

## create-secret-from-file

Create secret from file.

```
./create-secret-from-file.sh --context kind-demo --file resource.yaml --name sample --dry-run
create-secret-from-file.bat --context kind-demo --file resource.yaml --name sample --dry-run
```

## create-tls-secret

Create tls secret.

```
./create-tls-secret.sh --context kind-demo --cert example --file resource.yaml --name sample --dry-run
create-tls-secret.bat --context kind-demo --cert example --file resource.yaml --name sample --dry-run
```

## delete-secret

Delete secret.

```
./delete-secret.sh --context kind-demo --name sample --dry-run
delete-secret.bat --context kind-demo --name sample --dry-run
```

## get-secret-keys

Get secret keys.

```
./get-secret-keys.sh --name sample
get-secret-keys.bat --name sample
```

## get-secret-metadata

Get secret metadata.

```
./get-secret-metadata.sh --name sample
get-secret-metadata.bat --name sample
```

## get-secrets

Show secret names and types only. JSON wraps the redacted table.

```
./get-secrets.sh
get-secrets.bat
```
