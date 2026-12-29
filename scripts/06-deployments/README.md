# 06-deployments

Use --help from this folder. Change commands below preview only.

## apply-deployment

Apply deployment.

```
./apply-deployment.sh --context kind-demo --file resource.yaml --dry-run
apply-deployment.bat --context kind-demo --file resource.yaml --dry-run
```

## create-deployment

Create deployment.

```
./create-deployment.sh --context kind-demo --image nginx --name sample --port 8080 --replicas 1 --tag 1.27.5 --dry-run
create-deployment.bat --context kind-demo --image nginx --name sample --port 8080 --replicas 1 --tag 1.27.5 --dry-run
```

## create-job

Create job.

```
./create-job.sh --context kind-demo --image nginx --name sample --tag 1.27.5 --dry-run
create-job.bat --context kind-demo --image nginx --name sample --tag 1.27.5 --dry-run
```

## delete-deployment

Delete deployment.

```
./delete-deployment.sh --context kind-demo --deployment java-api-server --dry-run
delete-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## describe-deployment

Describe deployment.

```
./describe-deployment.sh --deployment java-api-server
describe-deployment.bat --deployment java-api-server
```

## get-cronjobs

Get cronjobs.

```
./get-cronjobs.sh
get-cronjobs.bat
```

## get-daemonsets

Get daemonsets.

```
./get-daemonsets.sh
get-daemonsets.bat
```

## get-deployment-errors

Get deployment errors.

```
./get-deployment-errors.sh --deployment java-api-server
get-deployment-errors.bat --deployment java-api-server
```

## get-deployment-events

Get deployment events.

```
./get-deployment-events.sh --deployment java-api-server
get-deployment-events.bat --deployment java-api-server
```

## get-deployment-history

Get deployment history.

```
./get-deployment-history.sh --deployment java-api-server
get-deployment-history.bat --deployment java-api-server
```

## get-deployment-images

Get deployment images.

```
./get-deployment-images.sh --deployment java-api-server
get-deployment-images.bat --deployment java-api-server
```

## get-deployment-replicas

Get deployment replicas.

```
./get-deployment-replicas.sh --deployment java-api-server
get-deployment-replicas.bat --deployment java-api-server
```

## get-deployment-status

Get deployment status.

```
./get-deployment-status.sh --deployment java-api-server --timeout 300
get-deployment-status.bat --deployment java-api-server --timeout 300
```

## get-deployment-yaml

Get deployment yaml.

```
./get-deployment-yaml.sh --deployment java-api-server
get-deployment-yaml.bat --deployment java-api-server
```

## get-deployments

Get deployments.

```
./get-deployments.sh
get-deployments.bat
```

## get-failed-jobs

Get failed jobs.

```
./get-failed-jobs.sh
get-failed-jobs.bat
```

## get-jobs

Get jobs.

```
./get-jobs.sh
get-jobs.bat
```

## get-pod-disruption-budgets

Get pod disruption budgets.

```
./get-pod-disruption-budgets.sh
get-pod-disruption-budgets.bat
```

## get-replicasets

Get replicasets.

```
./get-replicasets.sh
get-replicasets.bat
```

## get-statefulsets

Get statefulsets.

```
./get-statefulsets.sh
get-statefulsets.bat
```

## pause-deployment

Pause deployment.

```
./pause-deployment.sh --context kind-demo --deployment java-api-server --dry-run
pause-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## restart-deployment

Restart deployment.

```
./restart-deployment.sh --context kind-demo --deployment java-api-server --dry-run
restart-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## resume-cronjob

Resume cronjob.

```
./resume-cronjob.sh --context kind-demo --name sample --dry-run
resume-cronjob.bat --context kind-demo --name sample --dry-run
```

## resume-deployment

Resume deployment.

```
./resume-deployment.sh --context kind-demo --deployment java-api-server --dry-run
resume-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## rollback-deployment

Rollback deployment.

```
./rollback-deployment.sh --context kind-demo --deployment java-api-server --dry-run
rollback-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## run-cronjob

Run cronjob.

```
./run-cronjob.sh --context kind-demo --cronjob example --name sample --dry-run
run-cronjob.bat --context kind-demo --cronjob example --name sample --dry-run
```

## scale-deployment

Scale deployment.

```
./scale-deployment.sh --context kind-demo --deployment java-api-server --replicas 1 --dry-run
scale-deployment.bat --context kind-demo --deployment java-api-server --replicas 1 --dry-run
```

## suspend-cronjob

Suspend cronjob.

```
./suspend-cronjob.sh --context kind-demo --name sample --dry-run
suspend-cronjob.bat --context kind-demo --name sample --dry-run
```

## update-deployment-image

Update deployment image.

```
./update-deployment-image.sh --context kind-demo --container example --deployment java-api-server --image nginx --tag 1.27.5 --dry-run
update-deployment-image.bat --context kind-demo --container example --deployment java-api-server --image nginx --tag 1.27.5 --dry-run
```

## wait-for-deployment

Wait for deployment.

```
./wait-for-deployment.sh --deployment java-api-server --timeout 300
wait-for-deployment.bat --deployment java-api-server --timeout 300
```

## watch-deployment

Watch deployment.

```
./watch-deployment.sh --deployment java-api-server
watch-deployment.bat --deployment java-api-server
```
