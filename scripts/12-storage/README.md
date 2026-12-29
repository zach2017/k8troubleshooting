# 12-storage

Use --help from this folder. Change commands below preview only.

## create-persistent-volume-claim

Create from a reviewed persistent-volume-claim manifest. The file controls the resource type and scope.

```
./create-persistent-volume-claim.sh --context kind-demo --file resource.yaml --dry-run
create-persistent-volume-claim.bat --context kind-demo --file resource.yaml --dry-run
```

## create-volume-snapshot

Create from a reviewed volume-snapshot manifest. The file controls the resource type and scope.

```
./create-volume-snapshot.sh --context kind-demo --file resource.yaml --dry-run
create-volume-snapshot.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-persistent-volume-claim

Delete persistent volume claim.

```
./delete-persistent-volume-claim.sh --context kind-demo --name sample --dry-run
delete-persistent-volume-claim.bat --context kind-demo --name sample --dry-run
```

## delete-volume-snapshot

Delete volume snapshot.

```
./delete-volume-snapshot.sh --context kind-demo --name sample --dry-run
delete-volume-snapshot.bat --context kind-demo --name sample --dry-run
```

## describe-persistent-volume

Describe persistent volume.

```
./describe-persistent-volume.sh --name sample
describe-persistent-volume.bat --name sample
```

## describe-persistent-volume-claim

Describe persistent volume claim.

```
./describe-persistent-volume-claim.sh --name sample
describe-persistent-volume-claim.bat --name sample
```

## get-persistent-volume-claims

Get persistent volume claims.

```
./get-persistent-volume-claims.sh
get-persistent-volume-claims.bat
```

## get-persistent-volumes

Get persistent volumes.

```
./get-persistent-volumes.sh
get-persistent-volumes.bat
```

## get-storage-classes

Get storage classes.

```
./get-storage-classes.sh
get-storage-classes.bat
```

## get-unbound-volumes

Get unbound volumes.

```
./get-unbound-volumes.sh
get-unbound-volumes.bat
```

## get-volume-snapshots

Get volume snapshots.

```
./get-volume-snapshots.sh
get-volume-snapshots.bat
```
