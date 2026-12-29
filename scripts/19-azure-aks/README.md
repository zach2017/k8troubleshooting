# 19-azure-aks

Use --help from this folder. Change commands below preview only.

## azure-login

Azure login.

```
./azure-login.sh --dry-run
azure-login.bat --dry-run
```

## azure-logout

Azure logout.

```
./azure-logout.sh --dry-run
azure-logout.bat --dry-run
```

## build-acr-image

Build acr image.

```
./build-acr-image.sh --directory . --file resource.yaml --image nginx --registry example --tag 1.27.5 --dry-run
build-acr-image.bat --directory . --file resource.yaml --image nginx --registry example --tag 1.27.5 --dry-run
```

## check-acr-access

Check acr access.

```
./check-acr-access.sh --registry example
check-acr-access.bat --registry example
```

## check-aks-acr-integration

Check aks acr integration.

```
./check-aks-acr-integration.sh --cluster demo --registry example --resource-group example --dry-run
check-aks-acr-integration.bat --cluster demo --registry example --resource-group example --dry-run
```

## check-aks-azure-rbac

Check aks azure rbac.

```
./check-aks-azure-rbac.sh --cluster demo --resource-group example
check-aks-azure-rbac.bat --cluster demo --resource-group example
```

## check-aks-connectivity

Check aks connectivity.

```
./check-aks-connectivity.sh
check-aks-connectivity.bat
```

## check-aks-disk-csi

Check aks disk csi.

```
./check-aks-disk-csi.sh --cluster demo --resource-group example
check-aks-disk-csi.bat --cluster demo --resource-group example
```

## check-aks-file-csi

Check aks file csi.

```
./check-aks-file-csi.sh --cluster demo --resource-group example
check-aks-file-csi.bat --cluster demo --resource-group example
```

## check-aks-private-cluster

Check aks private cluster.

```
./check-aks-private-cluster.sh --cluster demo --resource-group example
check-aks-private-cluster.bat --cluster demo --resource-group example
```

## check-aks-workload-identity

Check aks workload identity.

```
./check-aks-workload-identity.sh --cluster demo --resource-group example
check-aks-workload-identity.bat --cluster demo --resource-group example
```

## check-azure-login

Check azure login.

```
./check-azure-login.sh
check-azure-login.bat
```

## convert-aks-kubeconfig

Convert aks kubeconfig.

```
./convert-aks-kubeconfig.sh --dry-run
convert-aks-kubeconfig.bat --dry-run
```

## get-acr-info

Get acr info.

```
./get-acr-info.sh --registry example
get-acr-info.bat --registry example
```

## get-aks-activity-logs

Get aks activity logs.

```
./get-aks-activity-logs.sh --resource-group example
get-aks-activity-logs.bat --resource-group example
```

## get-aks-addons

Get aks addons.

```
./get-aks-addons.sh --cluster demo --resource-group example
get-aks-addons.bat --cluster demo --resource-group example
```

## get-aks-cluster-info

Get aks cluster info.

```
./get-aks-cluster-info.sh --cluster demo --resource-group example
get-aks-cluster-info.bat --cluster demo --resource-group example
```

## get-aks-cluster-status

Get aks cluster status.

```
./get-aks-cluster-status.sh --cluster demo --resource-group example
get-aks-cluster-status.bat --cluster demo --resource-group example
```

## get-aks-cluster-version

Get aks cluster version.

```
./get-aks-cluster-version.sh --cluster demo --resource-group example
get-aks-cluster-version.bat --cluster demo --resource-group example
```

## get-aks-credentials

Get aks credentials.

```
./get-aks-credentials.sh --cluster demo --resource-group example --dry-run
get-aks-credentials.bat --cluster demo --resource-group example --dry-run
```

## get-aks-istio-status

Get aks istio status.

```
./get-aks-istio-status.sh --cluster demo --resource-group example
get-aks-istio-status.bat --cluster demo --resource-group example
```

## get-aks-keda-status

Get aks keda status.

```
./get-aks-keda-status.sh --cluster demo --resource-group example
get-aks-keda-status.bat --cluster demo --resource-group example
```

## get-aks-loadbalancers

Get aks loadbalancers.

```
./get-aks-loadbalancers.sh --resource-group example
get-aks-loadbalancers.bat --resource-group example
```

## get-aks-managed-identity

Get aks managed identity.

```
./get-aks-managed-identity.sh --cluster demo --resource-group example
get-aks-managed-identity.bat --cluster demo --resource-group example
```

## get-aks-monitoring-status

Get aks monitoring status.

```
./get-aks-monitoring-status.sh --cluster demo --resource-group example
get-aks-monitoring-status.bat --cluster demo --resource-group example
```

## get-aks-network-profile

Get aks network profile.

```
./get-aks-network-profile.sh --cluster demo --resource-group example
get-aks-network-profile.bat --cluster demo --resource-group example
```

## get-aks-node-pool-capacity

Get aks node pool capacity.

```
./get-aks-node-pool-capacity.sh --cluster demo --resource-group example
get-aks-node-pool-capacity.bat --cluster demo --resource-group example
```

## get-aks-node-pool-status

Get aks node pool status.

```
./get-aks-node-pool-status.sh --cluster demo --node-pool example --resource-group example
get-aks-node-pool-status.bat --cluster demo --node-pool example --resource-group example
```

## get-aks-node-pools

Get aks node pools.

```
./get-aks-node-pools.sh --cluster demo --resource-group example
get-aks-node-pools.bat --cluster demo --resource-group example
```

## get-aks-oidc-issuer

Get aks oidc issuer.

```
./get-aks-oidc-issuer.sh --cluster demo --resource-group example
get-aks-oidc-issuer.bat --cluster demo --resource-group example
```

## get-aks-public-ips

Get aks public ips.

```
./get-aks-public-ips.sh --resource-group example
get-aks-public-ips.bat --resource-group example
```

## get-aks-storage-classes

Get aks storage classes.

```
./get-aks-storage-classes.sh
get-aks-storage-classes.bat
```

## get-aks-upgrade-versions

Get aks upgrade versions.

```
./get-aks-upgrade-versions.sh --cluster demo --resource-group example
get-aks-upgrade-versions.bat --cluster demo --resource-group example
```

## get-azure-account

Get azure account.

```
./get-azure-account.sh
get-azure-account.bat
```

## get-azure-keyvault-info

Get azure keyvault info.

```
./get-azure-keyvault-info.sh --key-vault example
get-azure-keyvault-info.bat --key-vault example
```

## list-acr-registries

List acr registries.

```
./list-acr-registries.sh
list-acr-registries.bat
```

## list-acr-repositories

List acr repositories.

```
./list-acr-repositories.sh --registry example
list-acr-repositories.bat --registry example
```

## list-acr-tags

List acr tags.

```
./list-acr-tags.sh --image nginx --registry example
list-acr-tags.bat --image nginx --registry example
```

## list-aks-clusters

List aks clusters.

```
./list-aks-clusters.sh
list-aks-clusters.bat
```

## list-azure-resource-groups

List azure resource groups.

```
./list-azure-resource-groups.sh
list-azure-resource-groups.bat
```

## list-azure-subscriptions

List azure subscriptions.

```
./list-azure-subscriptions.sh
list-azure-subscriptions.bat
```

## login-acr

Login acr.

```
./login-acr.sh --registry example --dry-run
login-acr.bat --registry example --dry-run
```

## push-acr-image

Push acr image.

```
./push-acr-image.sh --image nginx --registry example --tag 1.27.5 --dry-run
push-acr-image.bat --image nginx --registry example --tag 1.27.5 --dry-run
```

## set-azure-subscription

Set azure subscription.

```
./set-azure-subscription.sh --subscription example --dry-run
set-azure-subscription.bat --subscription example --dry-run
```
