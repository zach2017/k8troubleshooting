# 43-troubleshooting

Use --help from this folder. Change commands below preview only.

## diagnose-certificate

Collect related resource states for certificate. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-certificate.sh
diagnose-certificate.bat
```

## diagnose-cluster

Diagnose cluster.

```
./diagnose-cluster.sh
diagnose-cluster.bat
```

## diagnose-crashloop

Collect related resource states for crashloop. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-crashloop.sh --pod api-123
diagnose-crashloop.bat --pod api-123
```

## diagnose-deployment

Diagnose deployment.

```
./diagnose-deployment.sh --deployment java-api-server
diagnose-deployment.bat --deployment java-api-server
```

## diagnose-dns

Diagnose dns.

```
./diagnose-dns.sh
diagnose-dns.bat
```

## diagnose-hpa

Diagnose hpa.

```
./diagnose-hpa.sh
diagnose-hpa.bat
```

## diagnose-image-pull

Collect related resource states for image-pull. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-image-pull.sh --pod api-123
diagnose-image-pull.bat --pod api-123
```

## diagnose-ingress

Diagnose ingress.

```
./diagnose-ingress.sh
diagnose-ingress.bat
```

## diagnose-istio

Diagnose istio.

```
./diagnose-istio.sh
diagnose-istio.bat
```

## diagnose-istio-gateway

Collect related resource states for istio-gateway. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-istio-gateway.sh
diagnose-istio-gateway.bat
```

## diagnose-java-startup

Collect related resource states for java-startup. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-java-startup.sh
diagnose-java-startup.bat
```

## diagnose-keda

Diagnose keda.

```
./diagnose-keda.sh
diagnose-keda.bat
```

## diagnose-keycloak

Diagnose keycloak.

```
./diagnose-keycloak.sh
diagnose-keycloak.bat
```

## diagnose-loadbalancer

Collect related resource states for loadbalancer. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-loadbalancer.sh
diagnose-loadbalancer.bat
```

## diagnose-mtls

Diagnose mtls.

```
./diagnose-mtls.sh
diagnose-mtls.bat
```

## diagnose-namespace

Diagnose namespace.

```
./diagnose-namespace.sh
diagnose-namespace.bat
```

## diagnose-network

Diagnose network.

```
./diagnose-network.sh
diagnose-network.bat
```

## diagnose-node

Diagnose node.

```
./diagnose-node.sh --node demo-worker
diagnose-node.bat --node demo-worker
```

## diagnose-oom

Collect related resource states for oom. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-oom.sh --pod api-123
diagnose-oom.bat --pod api-123
```

## diagnose-pending-pod

Collect related resource states for pending-pod. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-pending-pod.sh --pod api-123
diagnose-pending-pod.bat --pod api-123
```

## diagnose-pod

Diagnose pod.

```
./diagnose-pod.sh --pod api-123
diagnose-pod.bat --pod api-123
```

## diagnose-postgresql

Diagnose postgresql.

```
./diagnose-postgresql.sh
diagnose-postgresql.bat
```

## diagnose-probe-failure

Collect related resource states for probe-failure. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-probe-failure.sh --pod api-123
diagnose-probe-failure.bat --pod api-123
```

## diagnose-prometheus

Diagnose prometheus.

```
./diagnose-prometheus.sh
diagnose-prometheus.bat
```

## diagnose-service

Diagnose service.

```
./diagnose-service.sh --service java-api-server
diagnose-service.bat --service java-api-server
```

## diagnose-sidecar

Collect related resource states for sidecar. Use describe-pod and previous logs to confirm the cause.

```
./diagnose-sidecar.sh --pod api-123
diagnose-sidecar.bat --pod api-123
```

## diagnose-storage

Diagnose storage.

```
./diagnose-storage.sh
diagnose-storage.bat
```

## get-cluster-health

Diagnose cluster.

```
./get-cluster-health.sh
get-cluster-health.bat
```
