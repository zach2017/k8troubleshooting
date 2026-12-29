# 13-configmaps

Use --help from this folder. Change commands below preview only.

## create-configmap

Create from a reviewed configmap manifest. The file controls the resource type and scope.

```
./create-configmap.sh --context kind-demo --file resource.yaml --dry-run
create-configmap.bat --context kind-demo --file resource.yaml --dry-run
```

## create-configmap-from-file

Create configmap from file.

```
./create-configmap-from-file.sh --context kind-demo --file resource.yaml --name sample --dry-run
create-configmap-from-file.bat --context kind-demo --file resource.yaml --name sample --dry-run
```

## delete-configmap

Delete configmap.

```
./delete-configmap.sh --context kind-demo --name sample --dry-run
delete-configmap.bat --context kind-demo --name sample --dry-run
```

## describe-configmap

Describe configmap.

```
./describe-configmap.sh --name sample
describe-configmap.bat --name sample
```

## export-configmap

Export configmap.

```
./export-configmap.sh --name sample
export-configmap.bat --name sample
```

## get-configmaps

Get configmaps.

```
./get-configmaps.sh
get-configmaps.bat
```
