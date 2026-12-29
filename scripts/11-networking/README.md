# 11-networking

Use --help from this folder. Change commands below preview only.

## check-dns-resolution

Check dns resolution.

```
./check-dns-resolution.sh --host localhost --pod api-123
check-dns-resolution.bat --host localhost --pod api-123
```

## check-http-endpoint

Check http endpoint.

```
./check-http-endpoint.sh --host localhost --port 8080
check-http-endpoint.bat --host localhost --port 8080
```

## check-https-endpoint

Check https endpoint.

```
./check-https-endpoint.sh --host localhost --port 8080
check-https-endpoint.bat --host localhost --port 8080
```

## check-service-connectivity

Check service connectivity.

```
./check-service-connectivity.sh --pod api-123 --port 8080 --service java-api-server
check-service-connectivity.bat --pod api-123 --port 8080 --service java-api-server
```

## check-tcp-port

Check tcp port.

```
./check-tcp-port.sh --host localhost --pod api-123 --port 8080
check-tcp-port.bat --host localhost --pod api-123 --port 8080
```

## create-network-policy

Create from a reviewed network-policy manifest. The file controls the resource type and scope.

```
./create-network-policy.sh --context kind-demo --file resource.yaml --dry-run
create-network-policy.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-network-policy

Delete network policy.

```
./delete-network-policy.sh --context kind-demo --name sample --dry-run
delete-network-policy.bat --context kind-demo --name sample --dry-run
```

## delete-test-pod

Delete test pod.

```
./delete-test-pod.sh --context kind-demo --dry-run
delete-test-pod.bat --context kind-demo --dry-run
```

## deploy-curl-test-pod

Deploy curl test pod.

```
./deploy-curl-test-pod.sh --context kind-demo --dry-run
deploy-curl-test-pod.bat --context kind-demo --dry-run
```

## deploy-dns-test-pod

Deploy dns test pod.

```
./deploy-dns-test-pod.sh --context kind-demo --dry-run
deploy-dns-test-pod.bat --context kind-demo --dry-run
```

## deploy-mesh-test-pod

Deploy mesh test pod.

```
./deploy-mesh-test-pod.sh --context kind-demo --dry-run
deploy-mesh-test-pod.bat --context kind-demo --dry-run
```

## deploy-network-test-pod

Deploy network test pod.

```
./deploy-network-test-pod.sh --context kind-demo --dry-run
deploy-network-test-pod.bat --context kind-demo --dry-run
```

## deploy-nonmesh-test-pod

Deploy nonmesh test pod.

```
./deploy-nonmesh-test-pod.sh --context kind-demo --dry-run
deploy-nonmesh-test-pod.bat --context kind-demo --dry-run
```

## describe-ingress

Describe ingress.

```
./describe-ingress.sh --name sample
describe-ingress.bat --name sample
```

## get-gateway-classes

Get gateway classes.

```
./get-gateway-classes.sh
get-gateway-classes.bat
```

## get-gateways

Get gateways.

```
./get-gateways.sh
get-gateways.bat
```

## get-ingress

Get ingress.

```
./get-ingress.sh
get-ingress.bat
```

## get-ingress-classes

Get ingress classes.

```
./get-ingress-classes.sh
get-ingress-classes.bat
```

## get-network-policies

Get network policies.

```
./get-network-policies.sh
get-network-policies.bat
```
