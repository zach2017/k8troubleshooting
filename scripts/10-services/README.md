# 10-services

Use --help from this folder. Change commands below preview only.

## create-clusterip-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

```
./create-clusterip-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
create-clusterip-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-headless-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

```
./create-headless-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
create-headless-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-loadbalancer-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

```
./create-loadbalancer-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
create-loadbalancer-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-nodeport-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

```
./create-nodeport-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
create-nodeport-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## delete-service

Delete service.

```
./delete-service.sh --context kind-demo --service java-api-server --dry-run
delete-service.bat --context kind-demo --service java-api-server --dry-run
```

## describe-service

Describe service.

```
./describe-service.sh --service java-api-server
describe-service.bat --service java-api-server
```

## get-endpoint-slices

Get endpoint slices.

```
./get-endpoint-slices.sh
get-endpoint-slices.bat
```

## get-service-endpoints

Get service endpoints.

```
./get-service-endpoints.sh --service java-api-server
get-service-endpoints.bat --service java-api-server
```

## get-service-external-ip

Get service external ip.

```
./get-service-external-ip.sh --service java-api-server
get-service-external-ip.bat --service java-api-server
```

## get-service-ports

Get service ports.

```
./get-service-ports.sh --service java-api-server
get-service-ports.bat --service java-api-server
```

## get-service-selectors

Get service selectors.

```
./get-service-selectors.sh --service java-api-server
get-service-selectors.bat --service java-api-server
```

## get-service-status

Get service status.

```
./get-service-status.sh --service java-api-server
get-service-status.bat --service java-api-server
```

## get-services

Get services.

```
./get-services.sh
get-services.bat
```

## port-forward-service

Port forward service.

```
./port-forward-service.sh --port 8080 --service java-api-server --target-port 8080
port-forward-service.bat --port 8080 --service java-api-server --target-port 8080
```
