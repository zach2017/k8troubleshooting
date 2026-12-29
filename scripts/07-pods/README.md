# 07-pods

Use --help from this folder. Change commands below preview only.

## delete-pod

Delete pod.

```
./delete-pod.sh --context kind-demo --pod api-123 --dry-run
delete-pod.bat --context kind-demo --pod api-123 --dry-run
```

## describe-pod

Describe pod.

```
./describe-pod.sh --pod api-123
describe-pod.bat --pod api-123
```

## get-crashloop-pods

Get crashloop pods.

```
./get-crashloop-pods.sh
get-crashloop-pods.bat
```

## get-failed-pods

Get failed pods.

```
./get-failed-pods.sh
get-failed-pods.bat
```

## get-image-pull-errors

Get image pull errors.

```
./get-image-pull-errors.sh
get-image-pull-errors.bat
```

## get-oom-killed-pods

Get oom killed pods.

```
./get-oom-killed-pods.sh
get-oom-killed-pods.bat
```

## get-pending-pods

Get pending pods.

```
./get-pending-pods.sh
get-pending-pods.bat
```

## get-pod-conditions

Get pod conditions.

```
./get-pod-conditions.sh --pod api-123
get-pod-conditions.bat --pod api-123
```

## get-pod-containers

Get pod containers.

```
./get-pod-containers.sh --pod api-123
get-pod-containers.bat --pod api-123
```

## get-pod-details

Get pod details.

```
./get-pod-details.sh --pod api-123
get-pod-details.bat --pod api-123
```

## get-pod-errors

Get pod errors.

```
./get-pod-errors.sh --pod api-123
get-pod-errors.bat --pod api-123
```

## get-pod-events

Get pod events.

```
./get-pod-events.sh --pod api-123
get-pod-events.bat --pod api-123
```

## get-pod-images

Get pod images.

```
./get-pod-images.sh --pod api-123
get-pod-images.bat --pod api-123
```

## get-pod-ip

Get pod ip.

```
./get-pod-ip.sh --pod api-123
get-pod-ip.bat --pod api-123
```

## get-pod-node

Get pod node.

```
./get-pod-node.sh --pod api-123
get-pod-node.bat --pod api-123
```

## get-pod-ports

Get pod ports.

```
./get-pod-ports.sh --pod api-123
get-pod-ports.bat --pod api-123
```

## get-pod-probes

Get pod probes.

```
./get-pod-probes.sh --pod api-123
get-pod-probes.bat --pod api-123
```

## get-pod-resource-usage

Get pod resource usage.

```
./get-pod-resource-usage.sh --pod api-123
get-pod-resource-usage.bat --pod api-123
```

## get-pod-restarts

Get pod restarts.

```
./get-pod-restarts.sh --pod api-123
get-pod-restarts.bat --pod api-123
```

## get-pod-security-context

Get pod security context.

```
./get-pod-security-context.sh --pod api-123
get-pod-security-context.bat --pod api-123
```

## get-pod-service-account

Get pod service account.

```
./get-pod-service-account.sh --pod api-123
get-pod-service-account.bat --pod api-123
```

## get-pod-status

Get pod status.

```
./get-pod-status.sh --pod api-123
get-pod-status.bat --pod api-123
```

## get-pod-termination-reasons

Get pod termination reasons.

```
./get-pod-termination-reasons.sh --pod api-123
get-pod-termination-reasons.bat --pod api-123
```

## get-pod-volume-mounts

Get pod volume mounts.

```
./get-pod-volume-mounts.sh --pod api-123
get-pod-volume-mounts.bat --pod api-123
```

## get-pod-yaml

Get pod yaml.

```
./get-pod-yaml.sh --pod api-123
get-pod-yaml.bat --pod api-123
```

## get-pods

Get pods.

```
./get-pods.sh
get-pods.bat
```

## get-running-pods

Get running pods.

```
./get-running-pods.sh
get-running-pods.bat
```

## get-terminating-pods

Get terminating pods.

```
./get-terminating-pods.sh
get-terminating-pods.bat
```

## get-termination-reasons

Get pod termination reasons.

```
./get-termination-reasons.sh --pod api-123
get-termination-reasons.bat --pod api-123
```

## get-unhealthy-pods

Get unhealthy pods.

```
./get-unhealthy-pods.sh
get-unhealthy-pods.bat
```

## port-forward-pod

Port forward pod.

```
./port-forward-pod.sh --pod api-123 --port 8080 --target-port 8080
port-forward-pod.bat --pod api-123 --port 8080 --target-port 8080
```

## wait-for-pod

Wait for pod.

```
./wait-for-pod.sh --pod api-123 --timeout 300
wait-for-pod.bat --pod api-123 --timeout 300
```

## watch-pods

Watch pods.

```
./watch-pods.sh
watch-pods.bat
```
