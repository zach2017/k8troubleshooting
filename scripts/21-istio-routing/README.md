# 21-istio-routing

Use --help from this folder. Change commands below preview only.

## create-destination-rule

Apply a reviewed destination-rule manifest. Verify its kind, namespace and name first.

```
./create-destination-rule.sh --context kind-demo --file resource.yaml --dry-run
create-destination-rule.bat --context kind-demo --file resource.yaml --dry-run
```

## create-http-route

Apply a reviewed http-route manifest. Verify its kind, namespace and name first.

```
./create-http-route.sh --context kind-demo --file resource.yaml --dry-run
create-http-route.bat --context kind-demo --file resource.yaml --dry-run
```

## create-istio-gateway

Apply a reviewed istio-gateway manifest. Verify its kind, namespace and name first.

```
./create-istio-gateway.sh --context kind-demo --file resource.yaml --dry-run
create-istio-gateway.bat --context kind-demo --file resource.yaml --dry-run
```

## create-service-entry

Apply a reviewed service-entry manifest. Verify its kind, namespace and name first.

```
./create-service-entry.sh --context kind-demo --file resource.yaml --dry-run
create-service-entry.bat --context kind-demo --file resource.yaml --dry-run
```

## create-virtual-service

Apply a reviewed virtual-service manifest. Verify its kind, namespace and name first.

```
./create-virtual-service.sh --context kind-demo --file resource.yaml --dry-run
create-virtual-service.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-destination-rule

Delete destination rule.

```
./delete-destination-rule.sh --context kind-demo --name sample --dry-run
delete-destination-rule.bat --context kind-demo --name sample --dry-run
```

## delete-http-route

Delete http route.

```
./delete-http-route.sh --context kind-demo --name sample --dry-run
delete-http-route.bat --context kind-demo --name sample --dry-run
```

## delete-istio-gateway

Delete istio gateway.

```
./delete-istio-gateway.sh --context kind-demo --name sample --dry-run
delete-istio-gateway.bat --context kind-demo --name sample --dry-run
```

## delete-service-entry

Delete service entry.

```
./delete-service-entry.sh --context kind-demo --name sample --dry-run
delete-service-entry.bat --context kind-demo --name sample --dry-run
```

## delete-virtual-service

Delete virtual service.

```
./delete-virtual-service.sh --context kind-demo --name sample --dry-run
delete-virtual-service.bat --context kind-demo --name sample --dry-run
```

## describe-destination-rule

Describe destination rule.

```
./describe-destination-rule.sh --name sample
describe-destination-rule.bat --name sample
```

## describe-http-route

Describe http route.

```
./describe-http-route.sh --name sample
describe-http-route.bat --name sample
```

## describe-istio-gateway

Describe istio gateway.

```
./describe-istio-gateway.sh --name sample
describe-istio-gateway.bat --name sample
```

## describe-service-entry

Describe service entry.

```
./describe-service-entry.sh --name sample
describe-service-entry.bat --name sample
```

## describe-virtual-service

Describe virtual service.

```
./describe-virtual-service.sh --name sample
describe-virtual-service.bat --name sample
```

## get-destination-rules

Get destination rules.

```
./get-destination-rules.sh
get-destination-rules.bat
```

## get-http-routes

Get http routes.

```
./get-http-routes.sh
get-http-routes.bat
```

## get-istio-gateway

Get istio gateway.

```
./get-istio-gateway.sh --name sample
get-istio-gateway.bat --name sample
```

## get-istio-gateways

Get istio gateways.

```
./get-istio-gateways.sh
get-istio-gateways.bat
```

## get-service-entrys

Get service entrys.

```
./get-service-entrys.sh
get-service-entrys.bat
```

## get-virtual-services

Get virtual services.

```
./get-virtual-services.sh
get-virtual-services.bat
```

## install-istio-routing

Manage istio-routing using Helm. Inspect existing releases and managed add-ons first.

```
./install-istio-routing.sh --context kind-demo --timeout 300 --dry-run
install-istio-routing.bat --context kind-demo --timeout 300 --dry-run
```

## uninstall-istio-routing

Uninstall istio routing.

```
./uninstall-istio-routing.sh --context kind-demo --dry-run
uninstall-istio-routing.bat --context kind-demo --dry-run
```

## upgrade-istio-routing

Manage istio-routing using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-istio-routing.sh --context kind-demo --timeout 300 --dry-run
upgrade-istio-routing.bat --context kind-demo --timeout 300 --dry-run
```
