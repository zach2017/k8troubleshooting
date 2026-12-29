# 30-java-deploy

Use --help from this folder. Change commands below preview only.

## delete-java-application

Delete java application.

```
./delete-java-application.sh --context kind-demo --release example --dry-run
delete-java-application.bat --context kind-demo --release example --dry-run
```

## deploy-java-admin

Deploy java admin.

```
./deploy-java-admin.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-admin.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-api-server

Deploy java api server.

```
./deploy-java-api-server.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-api-server.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-home

Deploy java home.

```
./deploy-java-home.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-home.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-mtls-client

Deploy java mtls client.

```
./deploy-java-mtls-client.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-mtls-client.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-mtls-server

Deploy java mtls server.

```
./deploy-java-mtls-server.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-mtls-server.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-service-client

Deploy java service client.

```
./deploy-java-service-client.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-service-client.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-web-client

Deploy java web client.

```
./deploy-java-web-client.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
deploy-java-web-client.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## get-java-application-logs

Get java application logs.

```
./get-java-application-logs.sh --deployment java-api-server
get-java-application-logs.bat --deployment java-api-server
```

## get-java-application-status

Get java application status.

```
./get-java-application-status.sh --deployment java-api-server
get-java-application-status.bat --deployment java-api-server
```
