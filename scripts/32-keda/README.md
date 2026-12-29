# 32-keda

Use --help from this folder. Change commands below preview only.

## add-keda-repository

Add keda repository.

```
./add-keda-repository.sh --dry-run
add-keda-repository.bat --dry-run
```

## create-queue-credentials

Create a random RabbitMQ password and KEDA connection Secret without displaying either.

```
./create-queue-credentials.sh --context kind-demo --dry-run
create-queue-credentials.bat --context kind-demo --dry-run
```

## create-scaled-job

Apply a reviewed scaled-job manifest. Verify its kind, namespace and name first.

```
./create-scaled-job.sh --context kind-demo --file resource.yaml --dry-run
create-scaled-job.bat --context kind-demo --file resource.yaml --dry-run
```

## create-scaled-object

Apply a reviewed scaled-object manifest. Verify its kind, namespace and name first.

```
./create-scaled-object.sh --context kind-demo --file resource.yaml --dry-run
create-scaled-object.bat --context kind-demo --file resource.yaml --dry-run
```

## create-trigger-authentication

Apply a reviewed trigger-authentication manifest. Verify its kind, namespace and name first.

```
./create-trigger-authentication.sh --context kind-demo --file resource.yaml --dry-run
create-trigger-authentication.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-scaled-job

Delete scaled job.

```
./delete-scaled-job.sh --context kind-demo --name sample --dry-run
delete-scaled-job.bat --context kind-demo --name sample --dry-run
```

## delete-scaled-object

Delete scaled object.

```
./delete-scaled-object.sh --context kind-demo --name sample --dry-run
delete-scaled-object.bat --context kind-demo --name sample --dry-run
```

## delete-trigger-authentication

Delete trigger authentication.

```
./delete-trigger-authentication.sh --context kind-demo --name sample --dry-run
delete-trigger-authentication.bat --context kind-demo --name sample --dry-run
```

## describe-scaled-job

Describe scaled job.

```
./describe-scaled-job.sh --name sample
describe-scaled-job.bat --name sample
```

## describe-scaled-object

Describe scaled object.

```
./describe-scaled-object.sh --name sample
describe-scaled-object.bat --name sample
```

## describe-trigger-authentication

Describe trigger authentication.

```
./describe-trigger-authentication.sh --name sample
describe-trigger-authentication.bat --name sample
```

## detect-keda-installation

Detect keda installation.

```
./detect-keda-installation.sh
detect-keda-installation.bat
```

## get-keda-errors

Get keda errors.

```
./get-keda-errors.sh
get-keda-errors.bat
```

## get-keda-logs

Get keda logs.

```
./get-keda-logs.sh
get-keda-logs.bat
```

## get-keda-metrics

Get keda metrics.

```
./get-keda-metrics.sh
get-keda-metrics.bat
```

## get-keda-metrics-server

Get keda metrics server.

```
./get-keda-metrics-server.sh
get-keda-metrics-server.bat
```

## get-keda-operator-status

Get keda operator status.

```
./get-keda-operator-status.sh
get-keda-operator-status.bat
```

## get-keda-pods

Get keda pods.

```
./get-keda-pods.sh
get-keda-pods.bat
```

## get-keda-service

Get keda service.

```
./get-keda-service.sh
get-keda-service.bat
```

## get-keda-status

Get keda status.

```
./get-keda-status.sh
get-keda-status.bat
```

## get-keda-webhook-status

Get keda webhook status.

```
./get-keda-webhook-status.sh
get-keda-webhook-status.bat
```

## get-scaled-jobs

Get scaled jobs.

```
./get-scaled-jobs.sh
get-scaled-jobs.bat
```

## get-scaled-objects

Get scaled objects.

```
./get-scaled-objects.sh
get-scaled-objects.bat
```

## get-trigger-authentication

Get trigger authentication.

```
./get-trigger-authentication.sh
get-trigger-authentication.bat
```

## install-keda

Manage keda using Helm. Inspect existing releases and managed add-ons first.

```
./install-keda.sh --context kind-demo --timeout 300 --dry-run
install-keda.bat --context kind-demo --timeout 300 --dry-run
```

## install-keda-scaling

Manage keda-scaling using Helm. Inspect existing releases and managed add-ons first.

```
./install-keda-scaling.sh --context kind-demo --timeout 300 --dry-run
install-keda-scaling.bat --context kind-demo --timeout 300 --dry-run
```

## install-queue-lab

Start the disposable RabbitMQ broker and publish sixty test messages.

```
./install-queue-lab.sh --context kind-demo --timeout 300 --dry-run
install-queue-lab.bat --context kind-demo --timeout 300 --dry-run
```

## pause-scaled-object

Pause scaled object.

```
./pause-scaled-object.sh --context kind-demo --name sample --dry-run
pause-scaled-object.bat --context kind-demo --name sample --dry-run
```

## port-forward-keda

Port forward keda.

```
./port-forward-keda.sh --port 8080 --target-port 8080
port-forward-keda.bat --port 8080 --target-port 8080
```

## resume-scaled-object

Resume scaled object.

```
./resume-scaled-object.sh --context kind-demo --name sample --dry-run
resume-scaled-object.bat --context kind-demo --name sample --dry-run
```

## uninstall-keda

Uninstall keda.

```
./uninstall-keda.sh --context kind-demo --dry-run
uninstall-keda.bat --context kind-demo --dry-run
```

## uninstall-keda-scaling

Uninstall keda scaling.

```
./uninstall-keda-scaling.sh --context kind-demo --dry-run
uninstall-keda-scaling.bat --context kind-demo --dry-run
```

## uninstall-queue-lab

Remove the broker and discard pending test messages.

```
./uninstall-queue-lab.sh --context kind-demo --dry-run
uninstall-queue-lab.bat --context kind-demo --dry-run
```

## upgrade-keda

Manage keda using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-keda.sh --context kind-demo --timeout 300 --dry-run
upgrade-keda.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-keda-scaling

Manage keda-scaling using Helm. Inspect existing releases and managed add-ons first.

```
./upgrade-keda-scaling.sh --context kind-demo --timeout 300 --dry-run
upgrade-keda-scaling.bat --context kind-demo --timeout 300 --dry-run
```

## watch-keda-scaling

Watch keda scaling.

```
./watch-keda-scaling.sh
watch-keda-scaling.bat
```
