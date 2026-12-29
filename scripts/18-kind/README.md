# 18-kind

Use --help from this folder. Change commands below preview only.

## check-kind-network

Check kind network.

```
./check-kind-network.sh
check-kind-network.bat
```

## check-kind-port-mappings

Check kind port mappings.

```
./check-kind-port-mappings.sh --cluster demo
check-kind-port-mappings.bat --cluster demo
```

## check-kind-registry

Check kind registry.

```
./check-kind-registry.sh
check-kind-registry.bat
```

## connect-kind-registry

Connect kind registry.

```
./connect-kind-registry.sh --dry-run
connect-kind-registry.bat --dry-run
```

## create-local-registry

Create local registry.

```
./create-local-registry.sh --dry-run
create-local-registry.bat --dry-run
```

## get-kind-cluster-status

Get kind cluster status.

```
./get-kind-cluster-status.sh --cluster demo
get-kind-cluster-status.bat --cluster demo
```

## get-kind-nodes

Get kind nodes.

```
./get-kind-nodes.sh --cluster demo
get-kind-nodes.bat --cluster demo
```

## list-kind-clusters

List kind clusters.

```
./list-kind-clusters.sh
list-kind-clusters.bat
```

## load-image-archive-into-kind

Load image archive into kind.

```
./load-image-archive-into-kind.sh --cluster demo --file resource.yaml --dry-run
load-image-archive-into-kind.bat --cluster demo --file resource.yaml --dry-run
```

## load-image-into-kind

Load image into kind.

```
./load-image-into-kind.sh --cluster demo --image nginx --tag 1.27.5 --dry-run
load-image-into-kind.bat --cluster demo --image nginx --tag 1.27.5 --dry-run
```
