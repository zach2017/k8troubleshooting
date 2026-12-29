# 15-rbac

Use --help from this folder. Change commands below preview only.

## check-current-user

Check current user.

```
./check-current-user.sh
check-current-user.bat
```

## check-service-account-permission

Check service account permission.

```
./check-service-account-permission.sh --name sample --namespace demo --resource example --verb example
check-service-account-permission.bat --name sample --namespace demo --resource example --verb example
```

## check-user-permission

Check user permission.

```
./check-user-permission.sh --resource example --verb example
check-user-permission.bat --resource example --verb example
```

## create-cluster-role

Create from a reviewed cluster-role manifest. The file controls the resource type and scope.

```
./create-cluster-role.sh --context kind-demo --file resource.yaml --dry-run
create-cluster-role.bat --context kind-demo --file resource.yaml --dry-run
```

## create-cluster-role-binding

Create from a reviewed cluster-role-binding manifest. The file controls the resource type and scope.

```
./create-cluster-role-binding.sh --context kind-demo --file resource.yaml --dry-run
create-cluster-role-binding.bat --context kind-demo --file resource.yaml --dry-run
```

## create-role

Create from a reviewed role manifest. The file controls the resource type and scope.

```
./create-role.sh --context kind-demo --file resource.yaml --dry-run
create-role.bat --context kind-demo --file resource.yaml --dry-run
```

## create-role-binding

Create from a reviewed role-binding manifest. The file controls the resource type and scope.

```
./create-role-binding.sh --context kind-demo --file resource.yaml --dry-run
create-role-binding.bat --context kind-demo --file resource.yaml --dry-run
```

## create-service-account

Create service account.

```
./create-service-account.sh --context kind-demo --name sample --dry-run
create-service-account.bat --context kind-demo --name sample --dry-run
```

## delete-cluster-role

Delete cluster role.

```
./delete-cluster-role.sh --context kind-demo --name sample --dry-run
delete-cluster-role.bat --context kind-demo --name sample --dry-run
```

## delete-cluster-role-binding

Delete cluster role binding.

```
./delete-cluster-role-binding.sh --context kind-demo --name sample --dry-run
delete-cluster-role-binding.bat --context kind-demo --name sample --dry-run
```

## delete-role

Delete role.

```
./delete-role.sh --context kind-demo --name sample --dry-run
delete-role.bat --context kind-demo --name sample --dry-run
```

## delete-role-binding

Delete role binding.

```
./delete-role-binding.sh --context kind-demo --name sample --dry-run
delete-role-binding.bat --context kind-demo --name sample --dry-run
```

## get-cluster-role-bindings

Get cluster role bindings.

```
./get-cluster-role-bindings.sh
get-cluster-role-bindings.bat
```

## get-cluster-roles

Get cluster roles.

```
./get-cluster-roles.sh
get-cluster-roles.bat
```

## get-effective-permissions

Get effective permissions.

```
./get-effective-permissions.sh
get-effective-permissions.bat
```

## get-role-bindings

Get role bindings.

```
./get-role-bindings.sh
get-role-bindings.bat
```

## get-roles

Get roles.

```
./get-roles.sh
get-roles.bat
```

## get-service-accounts

Get service accounts.

```
./get-service-accounts.sh
get-service-accounts.bat
```
