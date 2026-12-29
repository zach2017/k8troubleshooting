# 25-keycloak-realms

Use --help from this folder. Change commands below preview only.

## create-keycloak-group

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./create-keycloak-group.sh --name sample --dry-run
create-keycloak-group.bat --name sample --dry-run
```

## create-keycloak-role

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./create-keycloak-role.sh --name sample --dry-run
create-keycloak-role.bat --name sample --dry-run
```

## disable-keycloak-user

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./disable-keycloak-user.sh --name sample --dry-run
disable-keycloak-user.bat --name sample --dry-run
```

## enable-keycloak-user

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./enable-keycloak-user.sh --name sample --dry-run
enable-keycloak-user.bat --name sample --dry-run
```

## install-keycloak-realm

Manage keycloak-realm using Helm. Inspect existing releases and managed add-ons first.

```
./install-keycloak-realm.sh --context kind-demo --timeout 300 --dry-run
install-keycloak-realm.bat --context kind-demo --timeout 300 --dry-run
```

## list-keycloak-clients

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./list-keycloak-clients.sh
list-keycloak-clients.bat
```

## list-keycloak-groups

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./list-keycloak-groups.sh
list-keycloak-groups.bat
```

## list-keycloak-realms

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./list-keycloak-realms.sh
list-keycloak-realms.bat
```

## list-keycloak-roles

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./list-keycloak-roles.sh
list-keycloak-roles.bat
```

## list-keycloak-users

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./list-keycloak-users.sh
list-keycloak-users.bat
```

## logout-keycloak-user

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

```
./logout-keycloak-user.sh --name sample --dry-run
logout-keycloak-user.bat --name sample --dry-run
```

## uninstall-keycloak-realm

Uninstall keycloak realm.

```
./uninstall-keycloak-realm.sh --context kind-demo --dry-run
uninstall-keycloak-realm.bat --context kind-demo --dry-run
```

## upgrade-keycloak-realm

Manage keycloak-realm using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-keycloak-realm.sh --context kind-demo --timeout 300 --dry-run
upgrade-keycloak-realm.bat --context kind-demo --timeout 300 --dry-run
```
