# Task reference

## add-helm-repository

Add helm repository.

`helm repo add {name} {url}`

```
scripts/16-helm/add-helm-repository.sh --name sample --url https://example.org --dry-run
scripts\16-helm\add-helm-repository.bat --name sample --url https://example.org --dry-run
```

## add-istio-repository

Add istio repository.

`helm repo add istio https://istio-release.storage.googleapis.com/charts`

```
scripts/20-istio/add-istio-repository.sh --dry-run
scripts\20-istio\add-istio-repository.bat --dry-run
```

## add-keda-repository

Add keda repository.

`helm repo add kedacore https://kedacore.github.io/charts`

```
scripts/32-keda/add-keda-repository.sh --dry-run
scripts\32-keda\add-keda-repository.bat --dry-run
```

## analyze-istio

Analyze istio.

`i analyze`

```
scripts/20-istio/analyze-istio.sh
scripts\20-istio\analyze-istio.bat
```

## apply-deployment

Apply deployment.

`k apply -f {file}`

```
scripts/06-deployments/apply-deployment.sh --context kind-demo --file resource.yaml --dry-run
scripts\06-deployments\apply-deployment.bat --context kind-demo --file resource.yaml --dry-run
```

## azure-login

Azure login.

`az login --use-device-code`

```
scripts/19-azure-aks/azure-login.sh --dry-run
scripts\19-azure-aks\azure-login.bat --dry-run
```

## azure-logout

Azure logout.

`az logout`

```
scripts/19-azure-aks/azure-logout.sh --dry-run
scripts\19-azure-aks\azure-logout.bat --dry-run
```

## backup-configmap

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup configmap {name}`

```
scripts/39-backup/backup-configmap.sh --name sample
scripts\39-backup\backup-configmap.bat --name sample
```

## backup-deployment

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup deployment {name}`

```
scripts/39-backup/backup-deployment.sh --name sample
scripts\39-backup\backup-deployment.bat --name sample
```

## backup-destinationrule

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup destinationrule {name}`

```
scripts/39-backup/backup-destinationrule.sh --name sample
scripts\39-backup\backup-destinationrule.bat --name sample
```

## backup-networkpolicy

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup networkpolicy {name}`

```
scripts/39-backup/backup-networkpolicy.sh --name sample
scripts\39-backup\backup-networkpolicy.bat --name sample
```

## backup-postgresql

Write an unencrypted custom-format dump and hash. Use a private encrypted disk.

`@db {context} {file}`

```
scripts/39-backup/backup-postgresql.sh --context kind-demo --file resource.yaml --dry-run
scripts\39-backup\backup-postgresql.bat --context kind-demo --file resource.yaml --dry-run
```

## backup-role

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup role {name}`

```
scripts/39-backup/backup-role.sh --name sample
scripts\39-backup\backup-role.bat --name sample
```

## backup-rolebinding

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup rolebinding {name}`

```
scripts/39-backup/backup-rolebinding.sh --name sample
scripts\39-backup\backup-rolebinding.bat --name sample
```

## backup-scaledobject

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup scaledobject {name}`

```
scripts/39-backup/backup-scaledobject.sh --name sample
scripts\39-backup\backup-scaledobject.bat --name sample
```

## backup-service

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup service {name}`

```
scripts/39-backup/backup-service.sh --name sample
scripts\39-backup\backup-service.bat --name sample
```

## backup-virtualservice

Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration.

`@backup virtualservice {name}`

```
scripts/39-backup/backup-virtualservice.sh --name sample
scripts\39-backup\backup-virtualservice.bat --name sample
```

## build-acr-image

Build acr image.

`az acr build -r {registry} -t {image}:{tag} -f {file} {directory}`

```
scripts/19-azure-aks/build-acr-image.sh --directory . --file resource.yaml --image nginx --registry example --tag 1.27.5 --dry-run
scripts\19-azure-aks\build-acr-image.bat --directory . --file resource.yaml --image nginx --registry example --tag 1.27.5 --dry-run
```

## build-all-java-applications

Package all seven applications with Maven and JDK 25.

`@build`

```
scripts/29-java-build/build-all-java-applications.sh --dry-run
scripts\29-java-build\build-all-java-applications.bat --dry-run
```

## build-docker-image

Build docker image.

`docker build -t {image}:{tag} -f {file} {directory}`

```
scripts/17-docker/build-docker-image.sh --directory . --file resource.yaml --image nginx --tag 1.27.5 --dry-run
scripts\17-docker\build-docker-image.bat --directory . --file resource.yaml --image nginx --tag 1.27.5 --dry-run
```

## build-java-application

Build java application.

`mvn -f {root}/applications/{name}/pom.xml clean package`

```
scripts/29-java-build/build-java-application.sh --name sample --dry-run
scripts\29-java-build\build-java-application.bat --name sample --dry-run
```

## build-java-docker-image

Build java docker image.

`docker build -t {image}:{tag} {root}/applications/{name}`

```
scripts/29-java-build/build-java-docker-image.sh --image nginx --name sample --tag 1.27.5 --dry-run
scripts\29-java-build\build-java-docker-image.bat --image nginx --name sample --tag 1.27.5 --dry-run
```

## build-multiarch-image

Build multiarch image.

`docker buildx build --platform linux/amd64,linux/arm64 -t {image}:{tag} --push {directory}`

```
scripts/17-docker/build-multiarch-image.sh --directory . --image nginx --tag 1.27.5 --dry-run
scripts\17-docker\build-multiarch-image.bat --directory . --image nginx --tag 1.27.5 --dry-run
```

## check-acr-access

Check acr access.

`az acr check-health -n {registry}`

```
scripts/19-azure-aks/check-acr-access.sh --registry example
scripts\19-azure-aks\check-acr-access.bat --registry example
```

## check-aks-acr-integration

Check aks acr integration.

`az aks check-acr -g {resource-group} -n {cluster} --acr {registry}.azurecr.io`

```
scripts/19-azure-aks/check-aks-acr-integration.sh --cluster demo --registry example --resource-group example --dry-run
scripts\19-azure-aks\check-aks-acr-integration.bat --cluster demo --registry example --resource-group example --dry-run
```

## check-aks-azure-rbac

Check aks azure rbac.

`az aks show -g {resource-group} -n {cluster} --query aadProfile`

```
scripts/19-azure-aks/check-aks-azure-rbac.sh --cluster demo --resource-group example
scripts\19-azure-aks\check-aks-azure-rbac.bat --cluster demo --resource-group example
```

## check-aks-connectivity

Check aks connectivity.

`k get nodes`

```
scripts/19-azure-aks/check-aks-connectivity.sh
scripts\19-azure-aks\check-aks-connectivity.bat
```

## check-aks-disk-csi

Check aks disk csi.

`az aks show -g {resource-group} -n {cluster} --query storageProfile.diskCSIDriver`

```
scripts/19-azure-aks/check-aks-disk-csi.sh --cluster demo --resource-group example
scripts\19-azure-aks\check-aks-disk-csi.bat --cluster demo --resource-group example
```

## check-aks-file-csi

Check aks file csi.

`az aks show -g {resource-group} -n {cluster} --query storageProfile.fileCSIDriver`

```
scripts/19-azure-aks/check-aks-file-csi.sh --cluster demo --resource-group example
scripts\19-azure-aks\check-aks-file-csi.bat --cluster demo --resource-group example
```

## check-aks-private-cluster

Check aks private cluster.

`az aks show -g {resource-group} -n {cluster} --query apiServerAccessProfile`

```
scripts/19-azure-aks/check-aks-private-cluster.sh --cluster demo --resource-group example
scripts\19-azure-aks\check-aks-private-cluster.bat --cluster demo --resource-group example
```

## check-aks-workload-identity

Check aks workload identity.

`az aks show -g {resource-group} -n {cluster} --query securityProfile.workloadIdentity`

```
scripts/19-azure-aks/check-aks-workload-identity.sh --cluster demo --resource-group example
scripts\19-azure-aks\check-aks-workload-identity.bat --cluster demo --resource-group example
```

## check-api-server

Check api server.

`k get --raw=/livez`

```
scripts/02-cluster/check-api-server.sh
scripts\02-cluster\check-api-server.bat
```

## check-azure-cli

Check azure cli.

`az version`

```
scripts/00-prerequisites/check-azure-cli.sh
scripts\00-prerequisites\check-azure-cli.bat
```

## check-azure-login

Check azure login.

`az account show`

```
scripts/19-azure-aks/check-azure-login.sh
scripts\19-azure-aks\check-azure-login.bat
```

## check-cluster-access

Check cluster access.

`k get --raw=/readyz`

```
scripts/00-prerequisites/check-cluster-access.sh
scripts\00-prerequisites\check-cluster-access.bat
```

## check-cluster-connectivity

Check api server.

`k get --raw=/livez`

```
scripts/02-cluster/check-cluster-connectivity.sh
scripts\02-cluster\check-cluster-connectivity.bat
```

## check-cluster-permissions

Check cluster permissions.

`k auth can-i --list`

```
scripts/02-cluster/check-cluster-permissions.sh
scripts\02-cluster\check-cluster-permissions.bat
```

## check-controller-manager

List visible system pods. Empty results may indicate a managed control plane.

`k get pods -n kube-system -l component=kube-controller-manager`

```
scripts/02-cluster/check-controller-manager.sh
scripts\02-cluster\check-controller-manager.bat
```

## check-core-dns

List visible system pods. Empty results may indicate a managed control plane.

`k get pods -n kube-system -l k8s-app=kube-dns`

```
scripts/02-cluster/check-core-dns.sh
scripts\02-cluster\check-core-dns.bat
```

## check-curl

Check curl.

`curl --version`

```
scripts/00-prerequisites/check-curl.sh
scripts\00-prerequisites\check-curl.bat
```

## check-current-user

Check current user.

`k auth whoami`

```
scripts/15-rbac/check-current-user.sh
scripts\15-rbac\check-current-user.bat
```

## check-dns-resolution

Check dns resolution.

`k exec {pod} -- nslookup {host}`

```
scripts/11-networking/check-dns-resolution.sh --host localhost --pod api-123
scripts\11-networking\check-dns-resolution.bat --host localhost --pod api-123
```

## check-docker

Check docker.

`docker version`

```
scripts/00-prerequisites/check-docker.sh
scripts\00-prerequisites\check-docker.bat
```

## check-etcd-status

List visible system pods. Empty results may indicate a managed control plane.

`k get pods -n kube-system -l component=etcd`

```
scripts/02-cluster/check-etcd-status.sh
scripts\02-cluster\check-etcd-status.bat
```

## check-git

Check git.

`git version`

```
scripts/00-prerequisites/check-git.sh
scripts\00-prerequisites\check-git.bat
```

## check-helm

Check helm.

`helm version`

```
scripts/00-prerequisites/check-helm.sh
scripts\00-prerequisites\check-helm.bat
```

## check-http-endpoint

Check http endpoint.

`curl -fsS --max-time 15 http://{host}:{port}/`

```
scripts/11-networking/check-http-endpoint.sh --host localhost --port 8080
scripts\11-networking\check-http-endpoint.bat --host localhost --port 8080
```

## check-https-endpoint

Check https endpoint.

`curl -fsS --max-time 15 https://{host}:{port}/`

```
scripts/11-networking/check-https-endpoint.sh --host localhost --port 8080
scripts\11-networking\check-https-endpoint.bat --host localhost --port 8080
```

## check-istio-injection

Check istio injection.

`k get namespace {namespace} --show-labels`

```
scripts/04-namespaces/check-istio-injection.sh --namespace demo
scripts\04-namespaces\check-istio-injection.bat --namespace demo
```

## check-istioctl

Check istioctl.

`istioctl version --remote=false`

```
scripts/00-prerequisites/check-istioctl.sh
scripts\00-prerequisites\check-istioctl.bat
```

## check-java

Check java.

`java -version`

```
scripts/00-prerequisites/check-java.sh
scripts\00-prerequisites\check-java.bat
```

## check-jq

Check jq.

`jq --version`

```
scripts/00-prerequisites/check-jq.sh
scripts\00-prerequisites\check-jq.bat
```

## check-jwks

Check jwks.

`curl -fsS {issuer}/protocol/openid-connect/certs`

```
scripts/31-sso/check-jwks.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
scripts\31-sso\check-jwks.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## check-keycloak-discovery

Check keycloak discovery.

`curl -fsS {issuer}/.well-known/openid-configuration`

```
scripts/24-keycloak/check-keycloak-discovery.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
scripts\24-keycloak\check-keycloak-discovery.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## check-keycloak-jwks

Check keycloak jwks.

`curl -fsS {issuer}/protocol/openid-connect/certs`

```
scripts/24-keycloak/check-keycloak-jwks.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
scripts\24-keycloak\check-keycloak-jwks.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## check-kind

Check kind.

`kind version`

```
scripts/00-prerequisites/check-kind.sh
scripts\00-prerequisites\check-kind.bat
```

## check-kind-network

Check kind network.

`docker network inspect kind`

```
scripts/18-kind/check-kind-network.sh
scripts\18-kind\check-kind-network.bat
```

## check-kind-port-mappings

Check kind port mappings.

`docker port {cluster}-control-plane`

```
scripts/18-kind/check-kind-port-mappings.sh --cluster demo
scripts\18-kind\check-kind-port-mappings.bat --cluster demo
```

## check-kind-registry

Check kind registry.

`docker port kind-registry`

```
scripts/18-kind/check-kind-registry.sh
scripts\18-kind\check-kind-registry.bat
```

## check-kubeconfig

Check kubeconfig.

`kubectl config current-context`

```
scripts/00-prerequisites/check-kubeconfig.sh
scripts\00-prerequisites\check-kubeconfig.bat
```

## check-kubectl

Check kubectl.

`kubectl version --client`

```
scripts/00-prerequisites/check-kubectl.sh
scripts\00-prerequisites\check-kubectl.bat
```

## check-kubelogin

Check kubelogin.

`kubelogin --version`

```
scripts/00-prerequisites/check-kubelogin.sh
scripts\00-prerequisites\check-kubelogin.bat
```

## check-maven

Check maven.

`mvn -v`

```
scripts/00-prerequisites/check-maven.sh
scripts\00-prerequisites\check-maven.bat
```

## check-metrics-server

Check metrics server.

`k get apiservice v1beta1.metrics.k8s.io`

```
scripts/02-cluster/check-metrics-server.sh
scripts\02-cluster\check-metrics-server.bat
```

## check-oidc-discovery

Check oidc discovery.

`curl -fsS {issuer}/.well-known/openid-configuration`

```
scripts/31-sso/check-oidc-discovery.sh --issuer https://keycloak.demo.local:8443/realms/demorealm
scripts\31-sso\check-oidc-discovery.bat --issuer https://keycloak.demo.local:8443/realms/demorealm
```

## check-openssl

Check openssl.

`openssl version`

```
scripts/00-prerequisites/check-openssl.sh
scripts\00-prerequisites\check-openssl.bat
```

## check-postgresql-readiness

Check postgresql readiness.

`k exec postgresql-0 -- pg_isready -U keycloak`

```
scripts/28-postgresql/check-postgresql-readiness.sh
scripts\28-postgresql\check-postgresql-readiness.bat
```

## check-powershell

Check powershell.

`pwsh --version`

```
scripts/00-prerequisites/check-powershell.sh
scripts\00-prerequisites\check-powershell.bat
```

## check-prerequisites

Find installed commands on PATH and report missing core tools.

`@tools`

```
scripts/00-prerequisites/check-prerequisites.sh
scripts\00-prerequisites\check-prerequisites.bat
```

## check-public-services

Check public services.

`@audit public-services`

```
scripts/41-security/check-public-services.sh
scripts\41-security\check-public-services.bat
```

## check-registry-access

Check registry access.

`docker manifest inspect {image}:{tag}`

```
scripts/00-prerequisites/check-registry-access.sh --image nginx --tag 1.27.5
scripts\00-prerequisites\check-registry-access.bat --image nginx --tag 1.27.5
```

## check-required-permissions

Check required permissions.

`k auth can-i --list`

```
scripts/00-prerequisites/check-required-permissions.sh
scripts\00-prerequisites\check-required-permissions.bat
```

## check-scheduler

List visible system pods. Empty results may indicate a managed control plane.

`k get pods -n kube-system -l component=kube-scheduler`

```
scripts/02-cluster/check-scheduler.sh
scripts\02-cluster\check-scheduler.bat
```

## check-secret-exists

Check secret exists.

`k describe secret {name}`

```
scripts/14-secrets/check-secret-exists.sh --name sample
scripts\14-secrets\check-secret-exists.bat --name sample
```

## check-service-account-permission

Check service account permission.

`k auth can-i {verb} {resource} --as=system:serviceaccount:{namespace}:{name}`

```
scripts/15-rbac/check-service-account-permission.sh --name sample --namespace demo --resource example --verb example
scripts\15-rbac\check-service-account-permission.bat --name sample --namespace demo --resource example --verb example
```

## check-service-connectivity

Check service connectivity.

`k exec {pod} -- curl -fsS --max-time 10 http://{service}:{port}/`

```
scripts/11-networking/check-service-connectivity.sh --pod api-123 --port 8080 --service java-api-server
scripts\11-networking\check-service-connectivity.bat --pod api-123 --port 8080 --service java-api-server
```

## check-sidecar-injection

Check istio injection.

`k get namespace {namespace} --show-labels`

```
scripts/04-namespaces/check-sidecar-injection.sh --namespace demo
scripts\04-namespaces\check-sidecar-injection.bat --namespace demo
```

## check-tcp-port

Check tcp port.

`k exec {pod} -- nc -z -w 5 {host} {port}`

```
scripts/11-networking/check-tcp-port.sh --host localhost --pod api-123 --port 8080
scripts\11-networking\check-tcp-port.bat --host localhost --pod api-123 --port 8080
```

## check-user-permission

Check user permission.

`k auth can-i {verb} {resource}`

```
scripts/15-rbac/check-user-permission.sh --resource example --verb example
scripts\15-rbac\check-user-permission.bat --resource example --verb example
```

## check-yq

Check yq.

`yq --version`

```
scripts/00-prerequisites/check-yq.sh
scripts\00-prerequisites\check-yq.bat
```

## clean-java-project

Clean java project.

`mvn -f {root}/applications/{name}/pom.xml clean`

```
scripts/29-java-build/clean-java-project.sh --name sample --dry-run
scripts\29-java-build\clean-java-project.bat --name sample --dry-run
```

## compile-java-project

Compile java project.

`mvn -f {root}/applications/{name}/pom.xml compile`

```
scripts/29-java-build/compile-java-project.sh --name sample --dry-run
scripts\29-java-build\compile-java-project.bat --name sample --dry-run
```

## connect-kind-registry

Connect kind registry.

`docker network connect kind kind-registry`

```
scripts/18-kind/connect-kind-registry.sh --dry-run
scripts\18-kind\connect-kind-registry.bat --dry-run
```

## convert-aks-kubeconfig

Convert aks kubeconfig.

`kubelogin convert-kubeconfig -l azurecli`

```
scripts/19-azure-aks/convert-aks-kubeconfig.sh --dry-run
scripts\19-azure-aks\convert-aks-kubeconfig.bat --dry-run
```

## cordon-node

Cordon node.

`k cordon {node}`

```
scripts/05-nodes/cordon-node.sh --context kind-demo --node demo-worker --dry-run
scripts\05-nodes\cordon-node.bat --context kind-demo --node demo-worker --dry-run
```

## create-authorization-policy

Apply a reviewed authorization-policy manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/22-istio-security/create-authorization-policy.sh --context kind-demo --file resource.yaml --dry-run
scripts\22-istio-security\create-authorization-policy.bat --context kind-demo --file resource.yaml --dry-run
```

## create-certificate

Apply a reviewed certificate manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/38-certificates/create-certificate.sh --context kind-demo --file resource.yaml --dry-run
scripts\38-certificates\create-certificate.bat --context kind-demo --file resource.yaml --dry-run
```

## create-cluster-issuer

Apply a reviewed cluster-issuer manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/38-certificates/create-cluster-issuer.sh --context kind-demo --file resource.yaml --dry-run
scripts\38-certificates\create-cluster-issuer.bat --context kind-demo --file resource.yaml --dry-run
```

## create-cluster-role

Create from a reviewed cluster-role manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/15-rbac/create-cluster-role.sh --context kind-demo --file resource.yaml --dry-run
scripts\15-rbac\create-cluster-role.bat --context kind-demo --file resource.yaml --dry-run
```

## create-cluster-role-binding

Create from a reviewed cluster-role-binding manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/15-rbac/create-cluster-role-binding.sh --context kind-demo --file resource.yaml --dry-run
scripts\15-rbac\create-cluster-role-binding.bat --context kind-demo --file resource.yaml --dry-run
```

## create-clusterip-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

`k expose deployment {deployment} --name={service} --port={port} --target-port={target-port} --type=ClusterIP`

```
scripts/10-services/create-clusterip-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
scripts\10-services\create-clusterip-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-configmap

Create from a reviewed configmap manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/13-configmaps/create-configmap.sh --context kind-demo --file resource.yaml --dry-run
scripts\13-configmaps\create-configmap.bat --context kind-demo --file resource.yaml --dry-run
```

## create-configmap-from-file

Create configmap from file.

`k create cm {name} --from-file={file}`

```
scripts/13-configmaps/create-configmap-from-file.sh --context kind-demo --file resource.yaml --name sample --dry-run
scripts\13-configmaps\create-configmap-from-file.bat --context kind-demo --file resource.yaml --name sample --dry-run
```

## create-demo-ca

Generate an isolated lab CA, server and client certificates and Java stores in a new directory.

`@tls`

```
scripts/23-mtls/create-demo-ca.sh --dry-run
scripts\23-mtls\create-demo-ca.bat --dry-run
```

## create-deployment

Create deployment.

`k create deployment {name} --image={image}:{tag} --replicas={replicas} --port={port}`

```
scripts/06-deployments/create-deployment.sh --context kind-demo --image nginx --name sample --port 8080 --replicas 1 --tag 1.27.5 --dry-run
scripts\06-deployments\create-deployment.bat --context kind-demo --image nginx --name sample --port 8080 --replicas 1 --tag 1.27.5 --dry-run
```

## create-destination-rule

Apply a reviewed destination-rule manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/21-istio-routing/create-destination-rule.sh --context kind-demo --file resource.yaml --dry-run
scripts\21-istio-routing\create-destination-rule.bat --context kind-demo --file resource.yaml --dry-run
```

## create-headless-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

`k expose deployment {deployment} --name={service} --port={port} --target-port={target-port} --cluster-ip=None`

```
scripts/10-services/create-headless-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
scripts\10-services\create-headless-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-hpa

Apply a reviewed hpa manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/33-autoscaling/create-hpa.sh --context kind-demo --file resource.yaml --dry-run
scripts\33-autoscaling\create-hpa.bat --context kind-demo --file resource.yaml --dry-run
```

## create-http-route

Apply a reviewed http-route manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/21-istio-routing/create-http-route.sh --context kind-demo --file resource.yaml --dry-run
scripts\21-istio-routing\create-http-route.bat --context kind-demo --file resource.yaml --dry-run
```

## create-issuer

Apply a reviewed issuer manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/38-certificates/create-issuer.sh --context kind-demo --file resource.yaml --dry-run
scripts\38-certificates\create-issuer.bat --context kind-demo --file resource.yaml --dry-run
```

## create-istio-gateway

Apply a reviewed istio-gateway manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/21-istio-routing/create-istio-gateway.sh --context kind-demo --file resource.yaml --dry-run
scripts\21-istio-routing\create-istio-gateway.bat --context kind-demo --file resource.yaml --dry-run
```

## create-job

Create job.

`k create job {name} --image={image}:{tag}`

```
scripts/06-deployments/create-job.sh --context kind-demo --image nginx --name sample --tag 1.27.5 --dry-run
scripts\06-deployments\create-job.bat --context kind-demo --image nginx --name sample --tag 1.27.5 --dry-run
```

## create-keycloak-group

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc group {name}`

```
scripts/25-keycloak-realms/create-keycloak-group.sh --name sample --dry-run
scripts\25-keycloak-realms\create-keycloak-group.bat --name sample --dry-run
```

## create-keycloak-role

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc role {name}`

```
scripts/25-keycloak-realms/create-keycloak-role.sh --name sample --dry-run
scripts\25-keycloak-realms\create-keycloak-role.bat --name sample --dry-run
```

## create-loadbalancer-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

`k expose deployment {deployment} --name={service} --port={port} --target-port={target-port} --type=LoadBalancer`

```
scripts/10-services/create-loadbalancer-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
scripts\10-services\create-loadbalancer-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-local-registry

Create local registry.

`docker run -d --restart=always -p 127.0.0.1:5001:5000 --name kind-registry registry:2.8.3`

```
scripts/18-kind/create-local-registry.sh --dry-run
scripts\18-kind\create-local-registry.bat --dry-run
```

## create-namespace

Create namespace.

`k create namespace {namespace}`

```
scripts/04-namespaces/create-namespace.sh --context kind-demo --namespace demo --dry-run
scripts\04-namespaces\create-namespace.bat --context kind-demo --namespace demo --dry-run
```

## create-network-policy

Create from a reviewed network-policy manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/11-networking/create-network-policy.sh --context kind-demo --file resource.yaml --dry-run
scripts\11-networking\create-network-policy.bat --context kind-demo --file resource.yaml --dry-run
```

## create-nodeport-service

Expose a deployment. LoadBalancer may create billable public infrastructure.

`k expose deployment {deployment} --name={service} --port={port} --target-port={target-port} --type=NodePort`

```
scripts/10-services/create-nodeport-service.sh --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
scripts\10-services\create-nodeport-service.bat --context kind-demo --deployment java-api-server --port 8080 --service java-api-server --target-port 8080 --dry-run
```

## create-peer-authentication

Apply a reviewed peer-authentication manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/22-istio-security/create-peer-authentication.sh --context kind-demo --file resource.yaml --dry-run
scripts\22-istio-security\create-peer-authentication.bat --context kind-demo --file resource.yaml --dry-run
```

## create-persistent-volume-claim

Create from a reviewed persistent-volume-claim manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/12-storage/create-persistent-volume-claim.sh --context kind-demo --file resource.yaml --dry-run
scripts\12-storage\create-persistent-volume-claim.bat --context kind-demo --file resource.yaml --dry-run
```

## create-queue-credentials

Create a random RabbitMQ password and KEDA connection Secret without displaying either.

`@queue`

```
scripts/32-keda/create-queue-credentials.sh --context kind-demo --dry-run
scripts\32-keda\create-queue-credentials.bat --context kind-demo --dry-run
```

## create-request-authentication

Apply a reviewed request-authentication manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/22-istio-security/create-request-authentication.sh --context kind-demo --file resource.yaml --dry-run
scripts\22-istio-security\create-request-authentication.bat --context kind-demo --file resource.yaml --dry-run
```

## create-role

Create from a reviewed role manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/15-rbac/create-role.sh --context kind-demo --file resource.yaml --dry-run
scripts\15-rbac\create-role.bat --context kind-demo --file resource.yaml --dry-run
```

## create-role-binding

Create from a reviewed role-binding manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/15-rbac/create-role-binding.sh --context kind-demo --file resource.yaml --dry-run
scripts\15-rbac\create-role-binding.bat --context kind-demo --file resource.yaml --dry-run
```

## create-scaled-job

Apply a reviewed scaled-job manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/32-keda/create-scaled-job.sh --context kind-demo --file resource.yaml --dry-run
scripts\32-keda\create-scaled-job.bat --context kind-demo --file resource.yaml --dry-run
```

## create-scaled-object

Apply a reviewed scaled-object manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/32-keda/create-scaled-object.sh --context kind-demo --file resource.yaml --dry-run
scripts\32-keda\create-scaled-object.bat --context kind-demo --file resource.yaml --dry-run
```

## create-secret-from-env

Create secret from env.

`k create secret generic {name} --from-env-file={file}`

```
scripts/14-secrets/create-secret-from-env.sh --context kind-demo --file resource.yaml --name sample --dry-run
scripts\14-secrets\create-secret-from-env.bat --context kind-demo --file resource.yaml --name sample --dry-run
```

## create-secret-from-file

Create secret from file.

`k create secret generic {name} --from-file={file}`

```
scripts/14-secrets/create-secret-from-file.sh --context kind-demo --file resource.yaml --name sample --dry-run
scripts\14-secrets\create-secret-from-file.bat --context kind-demo --file resource.yaml --name sample --dry-run
```

## create-service-account

Create service account.

`k create sa {name}`

```
scripts/15-rbac/create-service-account.sh --context kind-demo --name sample --dry-run
scripts\15-rbac\create-service-account.bat --context kind-demo --name sample --dry-run
```

## create-service-entry

Apply a reviewed service-entry manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/21-istio-routing/create-service-entry.sh --context kind-demo --file resource.yaml --dry-run
scripts\21-istio-routing\create-service-entry.bat --context kind-demo --file resource.yaml --dry-run
```

## create-service-monitor

Apply a reviewed service-monitor manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/34-prometheus/create-service-monitor.sh --context kind-demo --file resource.yaml --dry-run
scripts\34-prometheus\create-service-monitor.bat --context kind-demo --file resource.yaml --dry-run
```

## create-tls-secret

Create tls secret.

`k create secret tls {name} --cert={cert} --key={file}`

```
scripts/14-secrets/create-tls-secret.sh --context kind-demo --cert example --file resource.yaml --name sample --dry-run
scripts\14-secrets\create-tls-secret.bat --context kind-demo --cert example --file resource.yaml --name sample --dry-run
```

## create-trigger-authentication

Apply a reviewed trigger-authentication manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/32-keda/create-trigger-authentication.sh --context kind-demo --file resource.yaml --dry-run
scripts\32-keda\create-trigger-authentication.bat --context kind-demo --file resource.yaml --dry-run
```

## create-virtual-service

Apply a reviewed virtual-service manifest. Verify its kind, namespace and name first.

`k apply -f {file}`

```
scripts/21-istio-routing/create-virtual-service.sh --context kind-demo --file resource.yaml --dry-run
scripts\21-istio-routing\create-virtual-service.bat --context kind-demo --file resource.yaml --dry-run
```

## create-volume-snapshot

Create from a reviewed volume-snapshot manifest. The file controls the resource type and scope.

`k create -f {file}`

```
scripts/12-storage/create-volume-snapshot.sh --context kind-demo --file resource.yaml --dry-run
scripts\12-storage\create-volume-snapshot.bat --context kind-demo --file resource.yaml --dry-run
```

## delete-authorization-policy

Delete authorization policy.

`k delete authorizationpolicies {name}`

```
scripts/22-istio-security/delete-authorization-policy.sh --context kind-demo --name sample --dry-run
scripts\22-istio-security\delete-authorization-policy.bat --context kind-demo --name sample --dry-run
```

## delete-certificate

Delete certificate.

`k delete certificates {name}`

```
scripts/38-certificates/delete-certificate.sh --context kind-demo --name sample --dry-run
scripts\38-certificates\delete-certificate.bat --context kind-demo --name sample --dry-run
```

## delete-cluster-issuer

Delete cluster issuer.

`k delete clusterissuers {name}`

```
scripts/38-certificates/delete-cluster-issuer.sh --context kind-demo --name sample --dry-run
scripts\38-certificates\delete-cluster-issuer.bat --context kind-demo --name sample --dry-run
```

## delete-cluster-role

Delete cluster role.

`k delete clusterrole {name}`

```
scripts/15-rbac/delete-cluster-role.sh --context kind-demo --name sample --dry-run
scripts\15-rbac\delete-cluster-role.bat --context kind-demo --name sample --dry-run
```

## delete-cluster-role-binding

Delete cluster role binding.

`k delete clusterrolebinding {name}`

```
scripts/15-rbac/delete-cluster-role-binding.sh --context kind-demo --name sample --dry-run
scripts\15-rbac\delete-cluster-role-binding.bat --context kind-demo --name sample --dry-run
```

## delete-configmap

Delete configmap.

`k delete cm {name}`

```
scripts/13-configmaps/delete-configmap.sh --context kind-demo --name sample --dry-run
scripts\13-configmaps\delete-configmap.bat --context kind-demo --name sample --dry-run
```

## delete-deployment

Delete deployment.

`k delete deployment {deployment}`

```
scripts/06-deployments/delete-deployment.sh --context kind-demo --deployment java-api-server --dry-run
scripts\06-deployments\delete-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## delete-destination-rule

Delete destination rule.

`k delete destinationrules {name}`

```
scripts/21-istio-routing/delete-destination-rule.sh --context kind-demo --name sample --dry-run
scripts\21-istio-routing\delete-destination-rule.bat --context kind-demo --name sample --dry-run
```

## delete-hpa

Delete hpa.

`k delete hpa {name}`

```
scripts/33-autoscaling/delete-hpa.sh --context kind-demo --name sample --dry-run
scripts\33-autoscaling\delete-hpa.bat --context kind-demo --name sample --dry-run
```

## delete-http-route

Delete http route.

`k delete httproutes {name}`

```
scripts/21-istio-routing/delete-http-route.sh --context kind-demo --name sample --dry-run
scripts\21-istio-routing\delete-http-route.bat --context kind-demo --name sample --dry-run
```

## delete-issuer

Delete issuer.

`k delete issuers {name}`

```
scripts/38-certificates/delete-issuer.sh --context kind-demo --name sample --dry-run
scripts\38-certificates\delete-issuer.bat --context kind-demo --name sample --dry-run
```

## delete-istio-gateway

Delete istio gateway.

`k delete gateways.networking.istio.io {name}`

```
scripts/21-istio-routing/delete-istio-gateway.sh --context kind-demo --name sample --dry-run
scripts\21-istio-routing\delete-istio-gateway.bat --context kind-demo --name sample --dry-run
```

## delete-java-application

Delete java application.

`h uninstall {release}`

```
scripts/30-java-deploy/delete-java-application.sh --context kind-demo --release example --dry-run
scripts\30-java-deploy\delete-java-application.bat --context kind-demo --release example --dry-run
```

## delete-namespace

Delete namespace.

`k delete ns {namespace}`

```
scripts/04-namespaces/delete-namespace.sh --context kind-demo --namespace demo --dry-run
scripts\04-namespaces\delete-namespace.bat --context kind-demo --namespace demo --dry-run
```

## delete-network-policy

Delete network policy.

`k delete networkpolicy {name}`

```
scripts/11-networking/delete-network-policy.sh --context kind-demo --name sample --dry-run
scripts\11-networking\delete-network-policy.bat --context kind-demo --name sample --dry-run
```

## delete-peer-authentication

Delete peer authentication.

`k delete peerauthentications {name}`

```
scripts/22-istio-security/delete-peer-authentication.sh --context kind-demo --name sample --dry-run
scripts\22-istio-security\delete-peer-authentication.bat --context kind-demo --name sample --dry-run
```

## delete-persistent-volume-claim

Delete persistent volume claim.

`k delete pvc {name}`

```
scripts/12-storage/delete-persistent-volume-claim.sh --context kind-demo --name sample --dry-run
scripts\12-storage\delete-persistent-volume-claim.bat --context kind-demo --name sample --dry-run
```

## delete-pod

Delete pod.

`k delete pod {pod}`

```
scripts/07-pods/delete-pod.sh --context kind-demo --pod api-123 --dry-run
scripts\07-pods\delete-pod.bat --context kind-demo --pod api-123 --dry-run
```

## delete-request-authentication

Delete request authentication.

`k delete requestauthentications {name}`

```
scripts/22-istio-security/delete-request-authentication.sh --context kind-demo --name sample --dry-run
scripts\22-istio-security\delete-request-authentication.bat --context kind-demo --name sample --dry-run
```

## delete-role

Delete role.

`k delete role {name}`

```
scripts/15-rbac/delete-role.sh --context kind-demo --name sample --dry-run
scripts\15-rbac\delete-role.bat --context kind-demo --name sample --dry-run
```

## delete-role-binding

Delete role binding.

`k delete rolebinding {name}`

```
scripts/15-rbac/delete-role-binding.sh --context kind-demo --name sample --dry-run
scripts\15-rbac\delete-role-binding.bat --context kind-demo --name sample --dry-run
```

## delete-scaled-job

Delete scaled job.

`k delete scaledjobs {name}`

```
scripts/32-keda/delete-scaled-job.sh --context kind-demo --name sample --dry-run
scripts\32-keda\delete-scaled-job.bat --context kind-demo --name sample --dry-run
```

## delete-scaled-object

Delete scaled object.

`k delete scaledobjects {name}`

```
scripts/32-keda/delete-scaled-object.sh --context kind-demo --name sample --dry-run
scripts\32-keda\delete-scaled-object.bat --context kind-demo --name sample --dry-run
```

## delete-secret

Delete secret.

`k delete secret {name}`

```
scripts/14-secrets/delete-secret.sh --context kind-demo --name sample --dry-run
scripts\14-secrets\delete-secret.bat --context kind-demo --name sample --dry-run
```

## delete-service

Delete service.

`k delete svc {service}`

```
scripts/10-services/delete-service.sh --context kind-demo --service java-api-server --dry-run
scripts\10-services\delete-service.bat --context kind-demo --service java-api-server --dry-run
```

## delete-service-entry

Delete service entry.

`k delete serviceentries {name}`

```
scripts/21-istio-routing/delete-service-entry.sh --context kind-demo --name sample --dry-run
scripts\21-istio-routing\delete-service-entry.bat --context kind-demo --name sample --dry-run
```

## delete-service-monitor

Delete service monitor.

`k delete servicemonitors {name}`

```
scripts/34-prometheus/delete-service-monitor.sh --context kind-demo --name sample --dry-run
scripts\34-prometheus\delete-service-monitor.bat --context kind-demo --name sample --dry-run
```

## delete-test-pod

Delete test pod.

`k delete pod -l toolkit=test`

```
scripts/11-networking/delete-test-pod.sh --context kind-demo --dry-run
scripts\11-networking\delete-test-pod.bat --context kind-demo --dry-run
```

## delete-trigger-authentication

Delete trigger authentication.

`k delete triggerauthentications {name}`

```
scripts/32-keda/delete-trigger-authentication.sh --context kind-demo --name sample --dry-run
scripts\32-keda\delete-trigger-authentication.bat --context kind-demo --name sample --dry-run
```

## delete-virtual-service

Delete virtual service.

`k delete virtualservices {name}`

```
scripts/21-istio-routing/delete-virtual-service.sh --context kind-demo --name sample --dry-run
scripts\21-istio-routing\delete-virtual-service.bat --context kind-demo --name sample --dry-run
```

## delete-volume-snapshot

Delete volume snapshot.

`k delete volumesnapshot {name}`

```
scripts/12-storage/delete-volume-snapshot.sh --context kind-demo --name sample --dry-run
scripts\12-storage\delete-volume-snapshot.bat --context kind-demo --name sample --dry-run
```

## deploy-curl-test-pod

Deploy curl test pod.

`k run test-curl --image=curlimages/curl:8.15.0 --restart=Never --labels=toolkit=test --command -- sleep 3600`

```
scripts/11-networking/deploy-curl-test-pod.sh --context kind-demo --dry-run
scripts\11-networking\deploy-curl-test-pod.bat --context kind-demo --dry-run
```

## deploy-dns-test-pod

Deploy dns test pod.

`k run test-dns --image=busybox:1.37.0 --restart=Never --labels=toolkit=test --command -- sleep 3600`

```
scripts/11-networking/deploy-dns-test-pod.sh --context kind-demo --dry-run
scripts\11-networking\deploy-dns-test-pod.bat --context kind-demo --dry-run
```

## deploy-java-admin

Deploy java admin.

`h upgrade --install java-admin {root}/helm/java-application --set-string name=java-admin --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-admin.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-admin.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-api-server

Deploy java api server.

`h upgrade --install java-api-server {root}/helm/java-application --set-string name=java-api-server --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-api-server.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-api-server.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-home

Deploy java home.

`h upgrade --install java-home {root}/helm/java-application --set-string name=java-home --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-home.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-home.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-mtls-client

Deploy java mtls client.

`h upgrade --install java-mtls-client {root}/helm/java-application --set-string name=java-mtls-client --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-mtls-client.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-mtls-client.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-mtls-server

Deploy java mtls server.

`h upgrade --install java-mtls-server {root}/helm/java-application --set-string name=java-mtls-server --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-mtls-server.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-mtls-server.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-service-client

Deploy java service client.

`h upgrade --install java-service-client {root}/helm/java-application --set-string name=java-service-client --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-service-client.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-service-client.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-java-web-client

Deploy java web client.

`h upgrade --install java-web-client {root}/helm/java-application --set-string name=java-web-client --set-string image={image}:{tag} --set replicas={replicas} --wait`

```
scripts/30-java-deploy/deploy-java-web-client.sh --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
scripts\30-java-deploy\deploy-java-web-client.bat --context kind-demo --image nginx --replicas 1 --tag 1.27.5 --dry-run
```

## deploy-mesh-test-pod

Deploy mesh test pod.

`k run test-mesh --image=curlimages/curl:8.15.0 --restart=Never --labels=toolkit=test,sidecar.istio.io/inject=true --command -- sleep 3600`

```
scripts/11-networking/deploy-mesh-test-pod.sh --context kind-demo --dry-run
scripts\11-networking\deploy-mesh-test-pod.bat --context kind-demo --dry-run
```

## deploy-network-test-pod

Deploy network test pod.

`k run test-network --image=busybox:1.37.0 --restart=Never --labels=toolkit=test --command -- sleep 3600`

```
scripts/11-networking/deploy-network-test-pod.sh --context kind-demo --dry-run
scripts\11-networking\deploy-network-test-pod.bat --context kind-demo --dry-run
```

## deploy-nonmesh-test-pod

Deploy nonmesh test pod.

`k run test-nonmesh --image=curlimages/curl:8.15.0 --restart=Never --labels=toolkit=test,sidecar.istio.io/inject=false --command -- sleep 3600`

```
scripts/11-networking/deploy-nonmesh-test-pod.sh --context kind-demo --dry-run
scripts\11-networking\deploy-nonmesh-test-pod.bat --context kind-demo --dry-run
```

## describe-authorization-policy

Describe authorization policy.

`k describe authorizationpolicies {name}`

```
scripts/22-istio-security/describe-authorization-policy.sh --name sample
scripts\22-istio-security\describe-authorization-policy.bat --name sample
```

## describe-certificate

Describe certificate.

`k describe certificates {name}`

```
scripts/38-certificates/describe-certificate.sh --name sample
scripts\38-certificates\describe-certificate.bat --name sample
```

## describe-cluster-issuer

Describe cluster issuer.

`k describe clusterissuers {name}`

```
scripts/38-certificates/describe-cluster-issuer.sh --name sample
scripts\38-certificates\describe-cluster-issuer.bat --name sample
```

## describe-configmap

Describe configmap.

`k describe cm {name}`

```
scripts/13-configmaps/describe-configmap.sh --name sample
scripts\13-configmaps\describe-configmap.bat --name sample
```

## describe-context

Describe context.

`kubectl config get-contexts {context}`

```
scripts/03-contexts/describe-context.sh --context kind-demo
scripts\03-contexts\describe-context.bat --context kind-demo
```

## describe-deployment

Describe deployment.

`k describe deploy {deployment}`

```
scripts/06-deployments/describe-deployment.sh --deployment java-api-server
scripts\06-deployments\describe-deployment.bat --deployment java-api-server
```

## describe-destination-rule

Describe destination rule.

`k describe destinationrules {name}`

```
scripts/21-istio-routing/describe-destination-rule.sh --name sample
scripts\21-istio-routing\describe-destination-rule.bat --name sample
```

## describe-hpa

Describe hpa.

`k describe hpa {name}`

```
scripts/33-autoscaling/describe-hpa.sh --name sample
scripts\33-autoscaling\describe-hpa.bat --name sample
```

## describe-http-route

Describe http route.

`k describe httproutes {name}`

```
scripts/21-istio-routing/describe-http-route.sh --name sample
scripts\21-istio-routing\describe-http-route.bat --name sample
```

## describe-ingress

Describe ingress.

`k describe ingress {name}`

```
scripts/11-networking/describe-ingress.sh --name sample
scripts\11-networking\describe-ingress.bat --name sample
```

## describe-issuer

Describe issuer.

`k describe issuers {name}`

```
scripts/38-certificates/describe-issuer.sh --name sample
scripts\38-certificates\describe-issuer.bat --name sample
```

## describe-istio-gateway

Describe istio gateway.

`k describe gateways.networking.istio.io {name}`

```
scripts/21-istio-routing/describe-istio-gateway.sh --name sample
scripts\21-istio-routing\describe-istio-gateway.bat --name sample
```

## describe-namespace

Describe namespace.

`k describe namespace {namespace}`

```
scripts/04-namespaces/describe-namespace.sh --namespace demo
scripts\04-namespaces\describe-namespace.bat --namespace demo
```

## describe-node

Describe node.

`k describe node {node}`

```
scripts/05-nodes/describe-node.sh --node demo-worker
scripts\05-nodes\describe-node.bat --node demo-worker
```

## describe-peer-authentication

Describe peer authentication.

`k describe peerauthentications {name}`

```
scripts/22-istio-security/describe-peer-authentication.sh --name sample
scripts\22-istio-security\describe-peer-authentication.bat --name sample
```

## describe-persistent-volume

Describe persistent volume.

`k describe pv {name}`

```
scripts/12-storage/describe-persistent-volume.sh --name sample
scripts\12-storage\describe-persistent-volume.bat --name sample
```

## describe-persistent-volume-claim

Describe persistent volume claim.

`k describe pvc {name}`

```
scripts/12-storage/describe-persistent-volume-claim.sh --name sample
scripts\12-storage\describe-persistent-volume-claim.bat --name sample
```

## describe-pod

Describe pod.

`k describe pod {pod}`

```
scripts/07-pods/describe-pod.sh --pod api-123
scripts\07-pods\describe-pod.bat --pod api-123
```

## describe-request-authentication

Describe request authentication.

`k describe requestauthentications {name}`

```
scripts/22-istio-security/describe-request-authentication.sh --name sample
scripts\22-istio-security\describe-request-authentication.bat --name sample
```

## describe-scaled-job

Describe scaled job.

`k describe scaledjobs {name}`

```
scripts/32-keda/describe-scaled-job.sh --name sample
scripts\32-keda\describe-scaled-job.bat --name sample
```

## describe-scaled-object

Describe scaled object.

`k describe scaledobjects {name}`

```
scripts/32-keda/describe-scaled-object.sh --name sample
scripts\32-keda\describe-scaled-object.bat --name sample
```

## describe-service

Describe service.

`k describe service {service}`

```
scripts/10-services/describe-service.sh --service java-api-server
scripts\10-services\describe-service.bat --service java-api-server
```

## describe-service-entry

Describe service entry.

`k describe serviceentries {name}`

```
scripts/21-istio-routing/describe-service-entry.sh --name sample
scripts\21-istio-routing\describe-service-entry.bat --name sample
```

## describe-service-monitor

Describe service monitor.

`k describe servicemonitors {name}`

```
scripts/34-prometheus/describe-service-monitor.sh --name sample
scripts\34-prometheus\describe-service-monitor.bat --name sample
```

## describe-trigger-authentication

Describe trigger authentication.

`k describe triggerauthentications {name}`

```
scripts/32-keda/describe-trigger-authentication.sh --name sample
scripts\32-keda\describe-trigger-authentication.bat --name sample
```

## describe-virtual-service

Describe virtual service.

`k describe virtualservices {name}`

```
scripts/21-istio-routing/describe-virtual-service.sh --name sample
scripts\21-istio-routing\describe-virtual-service.bat --name sample
```

## detect-istio-installation

Detect istio installation.

`k get deploy -A -l app=istiod`

```
scripts/20-istio/detect-istio-installation.sh
scripts\20-istio\detect-istio-installation.bat
```

## detect-keda-installation

Detect keda installation.

`k get deploy -A -l app.kubernetes.io/name=keda-operator`

```
scripts/32-keda/detect-keda-installation.sh
scripts\32-keda\detect-keda-installation.bat
```

## diagnose-certificate

Collect related resource states for certificate. Use describe-pod and previous logs to confirm the cause.

`@report certificates certificaterequests issuers events`

```
scripts/43-troubleshooting/diagnose-certificate.sh
scripts\43-troubleshooting\diagnose-certificate.bat
```

## diagnose-cluster

Diagnose cluster.

`@report nodes pods deployments events services pvc`

```
scripts/43-troubleshooting/diagnose-cluster.sh
scripts\43-troubleshooting\diagnose-cluster.bat
```

## diagnose-crashloop

Collect related resource states for crashloop. Use describe-pod and previous logs to confirm the cause.

`@report pod/{pod} events`

```
scripts/43-troubleshooting/diagnose-crashloop.sh --pod api-123
scripts\43-troubleshooting\diagnose-crashloop.bat --pod api-123
```

## diagnose-deployment

Diagnose deployment.

`@report deployment/{deployment} replicasets pods events`

```
scripts/43-troubleshooting/diagnose-deployment.sh --deployment java-api-server
scripts\43-troubleshooting\diagnose-deployment.bat --deployment java-api-server
```

## diagnose-dns

Diagnose dns.

`@report services endpointslices events`

```
scripts/43-troubleshooting/diagnose-dns.sh
scripts\43-troubleshooting\diagnose-dns.bat
```

## diagnose-hpa

Diagnose hpa.

`@report hpa deployments events`

```
scripts/43-troubleshooting/diagnose-hpa.sh
scripts\43-troubleshooting\diagnose-hpa.bat
```

## diagnose-image-pull

Collect related resource states for image-pull. Use describe-pod and previous logs to confirm the cause.

`@report pod/{pod} events`

```
scripts/43-troubleshooting/diagnose-image-pull.sh --pod api-123
scripts\43-troubleshooting\diagnose-image-pull.bat --pod api-123
```

## diagnose-ingress

Diagnose ingress.

`@report ingresses services endpointslices events`

```
scripts/43-troubleshooting/diagnose-ingress.sh
scripts\43-troubleshooting\diagnose-ingress.bat
```

## diagnose-istio

Diagnose istio.

`@report virtualservices destinationrules gateways.networking.istio.io pods events`

```
scripts/43-troubleshooting/diagnose-istio.sh
scripts\43-troubleshooting\diagnose-istio.bat
```

## diagnose-istio-gateway

Collect related resource states for istio-gateway. Use describe-pod and previous logs to confirm the cause.

`@report gateways.networking.istio.io virtualservices destinationrules services endpointslices`

```
scripts/43-troubleshooting/diagnose-istio-gateway.sh
scripts\43-troubleshooting\diagnose-istio-gateway.bat
```

## diagnose-java-startup

Collect related resource states for java-startup. Use describe-pod and previous logs to confirm the cause.

`@report deployments pods events`

```
scripts/43-troubleshooting/diagnose-java-startup.sh
scripts\43-troubleshooting\diagnose-java-startup.bat
```

## diagnose-keda

Diagnose keda.

`@report scaledobjects hpa events`

```
scripts/43-troubleshooting/diagnose-keda.sh
scripts\43-troubleshooting\diagnose-keda.bat
```

## diagnose-keycloak

Diagnose keycloak.

`@report deployment/keycloak services events`

```
scripts/43-troubleshooting/diagnose-keycloak.sh
scripts\43-troubleshooting\diagnose-keycloak.bat
```

## diagnose-loadbalancer

Collect related resource states for loadbalancer. Use describe-pod and previous logs to confirm the cause.

`@report services endpointslices events`

```
scripts/43-troubleshooting/diagnose-loadbalancer.sh
scripts\43-troubleshooting\diagnose-loadbalancer.bat
```

## diagnose-mtls

Diagnose mtls.

`@report peerauthentications destinationrules authorizationpolicies pods`

```
scripts/43-troubleshooting/diagnose-mtls.sh
scripts\43-troubleshooting\diagnose-mtls.bat
```

## diagnose-namespace

Diagnose namespace.

`@report deployments services pods events pvc`

```
scripts/43-troubleshooting/diagnose-namespace.sh
scripts\43-troubleshooting\diagnose-namespace.bat
```

## diagnose-network

Diagnose network.

`@report networkpolicies services endpointslices pods`

```
scripts/43-troubleshooting/diagnose-network.sh
scripts\43-troubleshooting\diagnose-network.bat
```

## diagnose-node

Diagnose node.

`@report node/{node} events`

```
scripts/43-troubleshooting/diagnose-node.sh --node demo-worker
scripts\43-troubleshooting\diagnose-node.bat --node demo-worker
```

## diagnose-oom

Collect related resource states for oom. Use describe-pod and previous logs to confirm the cause.

`@report pod/{pod} events`

```
scripts/43-troubleshooting/diagnose-oom.sh --pod api-123
scripts\43-troubleshooting\diagnose-oom.bat --pod api-123
```

## diagnose-pending-pod

Collect related resource states for pending-pod. Use describe-pod and previous logs to confirm the cause.

`@report pod/{pod} pvc events`

```
scripts/43-troubleshooting/diagnose-pending-pod.sh --pod api-123
scripts\43-troubleshooting\diagnose-pending-pod.bat --pod api-123
```

## diagnose-pod

Diagnose pod.

`@report pod/{pod} events`

```
scripts/43-troubleshooting/diagnose-pod.sh --pod api-123
scripts\43-troubleshooting\diagnose-pod.bat --pod api-123
```

## diagnose-postgresql

Diagnose postgresql.

`@report sts/postgresql pvc events`

```
scripts/43-troubleshooting/diagnose-postgresql.sh
scripts\43-troubleshooting\diagnose-postgresql.bat
```

## diagnose-probe-failure

Collect related resource states for probe-failure. Use describe-pod and previous logs to confirm the cause.

`@report pod/{pod} events`

```
scripts/43-troubleshooting/diagnose-probe-failure.sh --pod api-123
scripts\43-troubleshooting\diagnose-probe-failure.bat --pod api-123
```

## diagnose-prometheus

Diagnose prometheus.

`@report prometheus servicemonitors pods events`

```
scripts/43-troubleshooting/diagnose-prometheus.sh
scripts\43-troubleshooting\diagnose-prometheus.bat
```

## diagnose-service

Diagnose service.

`@report service/{service} endpointslices pods events`

```
scripts/43-troubleshooting/diagnose-service.sh --service java-api-server
scripts\43-troubleshooting\diagnose-service.bat --service java-api-server
```

## diagnose-sidecar

Collect related resource states for sidecar. Use describe-pod and previous logs to confirm the cause.

`@report pod/{pod} events`

```
scripts/43-troubleshooting/diagnose-sidecar.sh --pod api-123
scripts\43-troubleshooting\diagnose-sidecar.bat --pod api-123
```

## diagnose-storage

Diagnose storage.

`@report pvc events`

```
scripts/43-troubleshooting/diagnose-storage.sh
scripts\43-troubleshooting\diagnose-storage.bat
```

## disable-istio-injection

Disable istio injection.

`k label namespace {namespace} istio-injection=disabled --overwrite`

```
scripts/04-namespaces/disable-istio-injection.sh --context kind-demo --namespace demo --dry-run
scripts\04-namespaces\disable-istio-injection.bat --context kind-demo --namespace demo --dry-run
```

## disable-keycloak-user

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc disable {name}`

```
scripts/25-keycloak-realms/disable-keycloak-user.sh --name sample --dry-run
scripts\25-keycloak-realms\disable-keycloak-user.bat --name sample --dry-run
```

## download-helm-chart

Download helm chart.

`helm pull {chart} --version {chart-version}`

```
scripts/16-helm/download-helm-chart.sh --chart ./helm/java-application --chart-version example --dry-run
scripts\16-helm\download-helm-chart.bat --chart ./helm/java-application --chart-version example --dry-run
```

## drain-node

Evict workloads while respecting disruption budgets. Check spare capacity first.

`k drain {node} --ignore-daemonsets --timeout={timeout}s`

```
scripts/05-nodes/drain-node.sh --context kind-demo --node demo-worker --timeout 300 --dry-run
scripts\05-nodes\drain-node.bat --context kind-demo --node demo-worker --timeout 300 --dry-run
```

## enable-istio-injection

Enable istio injection.

`k label namespace {namespace} istio-injection=enabled --overwrite`

```
scripts/04-namespaces/enable-istio-injection.sh --context kind-demo --namespace demo --dry-run
scripts\04-namespaces\enable-istio-injection.bat --context kind-demo --namespace demo --dry-run
```

## enable-keycloak-user

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc enable {name}`

```
scripts/25-keycloak-realms/enable-keycloak-user.sh --name sample --dry-run
scripts\25-keycloak-realms\enable-keycloak-user.bat --name sample --dry-run
```

## enable-mtls-permissive

Set namespace PeerAuthentication. Review all non-mesh callers before enforcement.

`@peer PERMISSIVE`

```
scripts/23-mtls/enable-mtls-permissive.sh --context kind-demo --dry-run
scripts\23-mtls\enable-mtls-permissive.bat --context kind-demo --dry-run
```

## enable-mtls-strict

Set namespace PeerAuthentication. Review all non-mesh callers before enforcement.

`@peer STRICT`

```
scripts/23-mtls/enable-mtls-strict.sh --context kind-demo --dry-run
scripts\23-mtls\enable-mtls-strict.bat --context kind-demo --dry-run
```

## export-configmap

Export configmap.

`k get cm {name} -o yaml`

```
scripts/13-configmaps/export-configmap.sh --name sample
scripts\13-configmaps\export-configmap.bat --name sample
```

## export-events

Export events.

`k get events -o json`

```
scripts/09-errors/export-events.sh
scripts\09-errors\export-events.bat
```

## export-image-archives

Export image archives.

`docker save -o {file} {image}:{tag}`

```
scripts/47-airgap/export-image-archives.sh --file resource.yaml --image nginx --tag 1.27.5 --dry-run
scripts\47-airgap\export-image-archives.bat --file resource.yaml --image nginx --tag 1.27.5 --dry-run
```

## export-logs

Export logs.

`k logs {pod}`

```
scripts/08-logs/export-logs.sh --pod api-123
scripts\08-logs\export-logs.bat --pod api-123
```

## follow-logs

Follow logs.

`k logs {pod} -f`

```
scripts/08-logs/follow-logs.sh --pod api-123
scripts\08-logs\follow-logs.bat --pod api-123
```

## generate-cluster-health-report

Generate cluster health report.

`@report nodes namespaces deployments pods services pvc events`

```
scripts/44-reporting/generate-cluster-health-report.sh
scripts\44-reporting\generate-cluster-health-report.bat
```

## generate-cluster-report

Generate cluster health report.

`@report nodes namespaces deployments pods services pvc events`

```
scripts/44-reporting/generate-cluster-report.sh
scripts\44-reporting\generate-cluster-report.bat
```

## generate-error-report

Generate error report.

`@report events pods`

```
scripts/44-reporting/generate-error-report.sh
scripts\44-reporting\generate-error-report.bat
```

## generate-full-platform-report

Generate full platform report.

`@report nodes namespaces deployments pods services pvc events virtualservices peerauthentications scaledobjects hpa`

```
scripts/44-reporting/generate-full-platform-report.sh
scripts\44-reporting\generate-full-platform-report.bat
```

## generate-network-report

Generate network report.

`@report networkpolicies services endpointslices ingresses`

```
scripts/44-reporting/generate-network-report.sh
scripts\44-reporting\generate-network-report.bat
```

## generate-script-index

Generate script index.

`@python tools/generate.py`

```
scripts/42-testing/generate-script-index.sh --dry-run
scripts\42-testing\generate-script-index.bat --dry-run
```

## generate-security-report

Generate security report.

`@report roles rolebindings serviceaccounts networkpolicies authorizationpolicies`

```
scripts/44-reporting/generate-security-report.sh
scripts\44-reporting\generate-security-report.bat
```

## generate-storage-report

Generate storage report.

`@report pv pvc storageclasses`

```
scripts/44-reporting/generate-storage-report.sh
scripts\44-reporting\generate-storage-report.bat
```

## get-acr-info

Get acr info.

`az acr show -n {registry}`

```
scripts/19-azure-aks/get-acr-info.sh --registry example
scripts\19-azure-aks\get-acr-info.bat --registry example
```

## get-aks-activity-logs

Get aks activity logs.

`az monitor activity-log list -g {resource-group}`

```
scripts/19-azure-aks/get-aks-activity-logs.sh --resource-group example
scripts\19-azure-aks\get-aks-activity-logs.bat --resource-group example
```

## get-aks-addons

Get aks addons.

`az aks show -g {resource-group} -n {cluster} --query addonProfiles`

```
scripts/19-azure-aks/get-aks-addons.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-addons.bat --cluster demo --resource-group example
```

## get-aks-cluster-info

Get aks cluster info.

`az aks show -g {resource-group} -n {cluster} --query @`

```
scripts/19-azure-aks/get-aks-cluster-info.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-cluster-info.bat --cluster demo --resource-group example
```

## get-aks-cluster-status

Get aks cluster status.

`az aks show -g {resource-group} -n {cluster} --query provisioningState`

```
scripts/19-azure-aks/get-aks-cluster-status.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-cluster-status.bat --cluster demo --resource-group example
```

## get-aks-cluster-version

Get aks cluster version.

`az aks show -g {resource-group} -n {cluster} --query kubernetesVersion`

```
scripts/19-azure-aks/get-aks-cluster-version.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-cluster-version.bat --cluster demo --resource-group example
```

## get-aks-credentials

Get aks credentials.

`az aks get-credentials -g {resource-group} -n {cluster}`

```
scripts/19-azure-aks/get-aks-credentials.sh --cluster demo --resource-group example --dry-run
scripts\19-azure-aks\get-aks-credentials.bat --cluster demo --resource-group example --dry-run
```

## get-aks-istio-status

Get aks istio status.

`az aks show -g {resource-group} -n {cluster} --query serviceMeshProfile`

```
scripts/19-azure-aks/get-aks-istio-status.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-istio-status.bat --cluster demo --resource-group example
```

## get-aks-keda-status

Get aks keda status.

`az aks show -g {resource-group} -n {cluster} --query workloadAutoScalerProfile.keda`

```
scripts/19-azure-aks/get-aks-keda-status.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-keda-status.bat --cluster demo --resource-group example
```

## get-aks-loadbalancers

Get aks loadbalancers.

`az network lb list -g {resource-group}`

```
scripts/19-azure-aks/get-aks-loadbalancers.sh --resource-group example
scripts\19-azure-aks\get-aks-loadbalancers.bat --resource-group example
```

## get-aks-managed-identity

Get aks managed identity.

`az aks show -g {resource-group} -n {cluster} --query identity`

```
scripts/19-azure-aks/get-aks-managed-identity.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-managed-identity.bat --cluster demo --resource-group example
```

## get-aks-monitoring-status

Get aks monitoring status.

`az aks show -g {resource-group} -n {cluster} --query azureMonitorProfile`

```
scripts/19-azure-aks/get-aks-monitoring-status.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-monitoring-status.bat --cluster demo --resource-group example
```

## get-aks-network-profile

Get aks network profile.

`az aks show -g {resource-group} -n {cluster} --query networkProfile`

```
scripts/19-azure-aks/get-aks-network-profile.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-network-profile.bat --cluster demo --resource-group example
```

## get-aks-node-pool-capacity

Get aks node pool capacity.

`az aks show -g {resource-group} -n {cluster} --query agentPoolProfiles`

```
scripts/19-azure-aks/get-aks-node-pool-capacity.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-node-pool-capacity.bat --cluster demo --resource-group example
```

## get-aks-node-pool-status

Get aks node pool status.

`az aks nodepool show -g {resource-group} --cluster-name {cluster} -n {node-pool}`

```
scripts/19-azure-aks/get-aks-node-pool-status.sh --cluster demo --node-pool example --resource-group example
scripts\19-azure-aks\get-aks-node-pool-status.bat --cluster demo --node-pool example --resource-group example
```

## get-aks-node-pools

Get aks node pools.

`az aks nodepool list -g {resource-group} --cluster-name {cluster}`

```
scripts/19-azure-aks/get-aks-node-pools.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-node-pools.bat --cluster demo --resource-group example
```

## get-aks-oidc-issuer

Get aks oidc issuer.

`az aks show -g {resource-group} -n {cluster} --query oidcIssuerProfile`

```
scripts/19-azure-aks/get-aks-oidc-issuer.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-oidc-issuer.bat --cluster demo --resource-group example
```

## get-aks-public-ips

Get aks public ips.

`az network public-ip list -g {resource-group}`

```
scripts/19-azure-aks/get-aks-public-ips.sh --resource-group example
scripts\19-azure-aks\get-aks-public-ips.bat --resource-group example
```

## get-aks-storage-classes

Get aks storage classes.

`k get storageclass`

```
scripts/19-azure-aks/get-aks-storage-classes.sh
scripts\19-azure-aks\get-aks-storage-classes.bat
```

## get-aks-upgrade-versions

Get aks upgrade versions.

`az aks get-upgrades -g {resource-group} -n {cluster}`

```
scripts/19-azure-aks/get-aks-upgrade-versions.sh --cluster demo --resource-group example
scripts\19-azure-aks\get-aks-upgrade-versions.bat --cluster demo --resource-group example
```

## get-application-errors

Get application errors.

`k logs {pod}`

```
scripts/08-logs/get-application-errors.sh --pod api-123
scripts\08-logs\get-application-errors.bat --pod api-123
```

## get-authorization-policies

Get authorization policies.

`k get authorizationpolicies`

```
scripts/22-istio-security/get-authorization-policies.sh
scripts\22-istio-security\get-authorization-policies.bat
```

## get-azure-account

Get azure account.

`az account show`

```
scripts/19-azure-aks/get-azure-account.sh
scripts\19-azure-aks\get-azure-account.bat
```

## get-azure-keyvault-info

Get azure keyvault info.

`az keyvault show -n {key-vault}`

```
scripts/19-azure-aks/get-azure-keyvault-info.sh --key-vault example
scripts\19-azure-aks\get-azure-keyvault-info.bat --key-vault example
```

## get-cert-manager-errors

Get cert manager errors.

`k get events --field-selector type=Warning`

```
scripts/38-certificates/get-cert-manager-errors.sh
scripts\38-certificates\get-cert-manager-errors.bat
```

## get-cert-manager-logs

Get cert manager logs.

`k logs deployment/cert-manager`

```
scripts/38-certificates/get-cert-manager-logs.sh
scripts\38-certificates\get-cert-manager-logs.bat
```

## get-cert-manager-pods

Get cert manager pods.

`k get pods`

```
scripts/38-certificates/get-cert-manager-pods.sh
scripts\38-certificates\get-cert-manager-pods.bat
```

## get-cert-manager-service

Get cert manager service.

`k get svc cert-manager`

```
scripts/38-certificates/get-cert-manager-service.sh
scripts\38-certificates\get-cert-manager-service.bat
```

## get-cert-manager-status

Get cert manager status.

`k get deployment cert-manager`

```
scripts/38-certificates/get-cert-manager-status.sh
scripts\38-certificates\get-cert-manager-status.bat
```

## get-certificate-expiration

Get certificate expiration.

`openssl x509 -in {cert} -noout -dates`

```
scripts/23-mtls/get-certificate-expiration.sh --cert example
scripts\23-mtls\get-certificate-expiration.bat --cert example
```

## get-certificates

Get certificates.

`k get certificates`

```
scripts/38-certificates/get-certificates.sh
scripts\38-certificates\get-certificates.bat
```

## get-cluster-api-resources

Get cluster api resources.

`k api-resources`

```
scripts/02-cluster/get-cluster-api-resources.sh
scripts\02-cluster\get-cluster-api-resources.bat
```

## get-cluster-api-versions

Get cluster api versions.

`k api-versions`

```
scripts/02-cluster/get-cluster-api-versions.sh
scripts\02-cluster\get-cluster-api-versions.bat
```

## get-cluster-capacity

Get cluster capacity.

`k get nodes -o custom-columns=NODE:.metadata.name,CPU:.status.allocatable.cpu,MEMORY:.status.allocatable.memory,PODS:.status.allocatable.pods`

```
scripts/02-cluster/get-cluster-capacity.sh
scripts\02-cluster\get-cluster-capacity.bat
```

## get-cluster-crds

Get cluster crds.

`k get crd`

```
scripts/02-cluster/get-cluster-crds.sh
scripts\02-cluster\get-cluster-crds.bat
```

## get-cluster-dns-status

Get cluster dns status.

`k get pods -n kube-system -l k8s-app=kube-dns`

```
scripts/02-cluster/get-cluster-dns-status.sh
scripts\02-cluster\get-cluster-dns-status.bat
```

## get-cluster-errors

Get cluster warnings.

`k get events -A --field-selector type=Warning`

```
scripts/02-cluster/get-cluster-errors.sh
scripts\02-cluster\get-cluster-errors.bat
```

## get-cluster-events

Get cluster events.

`k get events -A --sort-by=.metadata.creationTimestamp`

```
scripts/02-cluster/get-cluster-events.sh
scripts\02-cluster\get-cluster-events.bat
```

## get-cluster-health

Diagnose cluster.

`@report nodes pods deployments events services pvc`

```
scripts/43-troubleshooting/get-cluster-health.sh
scripts\43-troubleshooting\get-cluster-health.bat
```

## get-cluster-info

Get cluster info.

`k cluster-info`

```
scripts/02-cluster/get-cluster-info.sh
scripts\02-cluster\get-cluster-info.bat
```

## get-cluster-issuers

Get cluster issuers.

`k get clusterissuers`

```
scripts/38-certificates/get-cluster-issuers.sh
scripts\38-certificates\get-cluster-issuers.bat
```

## get-cluster-limit-ranges

Get cluster limit ranges.

`k get limitrange -A`

```
scripts/02-cluster/get-cluster-limit-ranges.sh
scripts\02-cluster\get-cluster-limit-ranges.bat
```

## get-cluster-metrics

Get cluster metrics.

`k top pods -A`

```
scripts/02-cluster/get-cluster-metrics.sh
scripts\02-cluster\get-cluster-metrics.bat
```

## get-cluster-resource-quotas

Get cluster resource quotas.

`k get resourcequota -A`

```
scripts/02-cluster/get-cluster-resource-quotas.sh
scripts\02-cluster\get-cluster-resource-quotas.bat
```

## get-cluster-resources

Get cluster resources.

`k get all -A`

```
scripts/02-cluster/get-cluster-resources.sh
scripts\02-cluster\get-cluster-resources.bat
```

## get-cluster-role-bindings

Get cluster role bindings.

`k get clusterrolebindings -o wide`

```
scripts/15-rbac/get-cluster-role-bindings.sh
scripts\15-rbac\get-cluster-role-bindings.bat
```

## get-cluster-roles

Get cluster roles.

`k get clusterroles -o wide`

```
scripts/15-rbac/get-cluster-roles.sh
scripts\15-rbac\get-cluster-roles.bat
```

## get-cluster-status

Get cluster status.

`k get --raw=/readyz?verbose`

```
scripts/02-cluster/get-cluster-status.sh
scripts\02-cluster\get-cluster-status.bat
```

## get-cluster-usage

Get cluster usage.

`k top nodes`

```
scripts/02-cluster/get-cluster-usage.sh
scripts\02-cluster\get-cluster-usage.bat
```

## get-cluster-version

Get cluster version.

`k version`

```
scripts/02-cluster/get-cluster-version.sh
scripts\02-cluster\get-cluster-version.bat
```

## get-cluster-warnings

Get cluster warnings.

`k get events -A --field-selector type=Warning`

```
scripts/02-cluster/get-cluster-warnings.sh
scripts\02-cluster\get-cluster-warnings.bat
```

## get-configmaps

Get configmaps.

`k get configmaps -o wide`

```
scripts/13-configmaps/get-configmaps.sh
scripts\13-configmaps\get-configmaps.bat
```

## get-container-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs {pod} -c {container}`

```
scripts/08-logs/get-container-logs.sh --container example --pod api-123
scripts\08-logs\get-container-logs.bat --container example --pod api-123
```

## get-control-plane-status

Get control plane status.

`k get --raw=/readyz?verbose`

```
scripts/02-cluster/get-control-plane-status.sh
scripts\02-cluster\get-control-plane-status.bat
```

## get-crashloop-pods

Get crashloop pods.

`k get pods -o json`

```
scripts/07-pods/get-crashloop-pods.sh
scripts\07-pods\get-crashloop-pods.bat
```

## get-cronjobs

Get cronjobs.

`k get cronjobs -o wide`

```
scripts/06-deployments/get-cronjobs.sh
scripts\06-deployments\get-cronjobs.bat
```

## get-current-context

Get current context.

`kubectl config current-context`

```
scripts/03-contexts/get-current-context.sh
scripts\03-contexts\get-current-context.bat
```

## get-daemonsets

Get daemonsets.

`k get daemonsets -o wide`

```
scripts/06-deployments/get-daemonsets.sh
scripts\06-deployments\get-daemonsets.bat
```

## get-deployment-errors

Get deployment errors.

`k get events --field-selector involvedObject.name={deployment},type=Warning`

```
scripts/06-deployments/get-deployment-errors.sh --deployment java-api-server
scripts\06-deployments\get-deployment-errors.bat --deployment java-api-server
```

## get-deployment-events

Get deployment events.

`k get events --field-selector involvedObject.name={deployment}`

```
scripts/06-deployments/get-deployment-events.sh --deployment java-api-server
scripts\06-deployments\get-deployment-events.bat --deployment java-api-server
```

## get-deployment-history

Get deployment history.

`k rollout history deploy/{deployment}`

```
scripts/06-deployments/get-deployment-history.sh --deployment java-api-server
scripts\06-deployments\get-deployment-history.bat --deployment java-api-server
```

## get-deployment-images

Get deployment images.

`k get deploy {deployment} -o jsonpath={.spec.template.spec.containers[*].image}`

```
scripts/06-deployments/get-deployment-images.sh --deployment java-api-server
scripts\06-deployments\get-deployment-images.bat --deployment java-api-server
```

## get-deployment-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs deployment/{deployment} --all-pods=true --prefix`

```
scripts/08-logs/get-deployment-logs.sh --deployment java-api-server
scripts\08-logs\get-deployment-logs.bat --deployment java-api-server
```

## get-deployment-replicas

Get deployment replicas.

`k get deploy {deployment} -o jsonpath={.status.readyReplicas}`

```
scripts/06-deployments/get-deployment-replicas.sh --deployment java-api-server
scripts\06-deployments\get-deployment-replicas.bat --deployment java-api-server
```

## get-deployment-status

Get deployment status.

`k rollout status deployment/{deployment} --timeout={timeout}s`

```
scripts/06-deployments/get-deployment-status.sh --deployment java-api-server --timeout 300
scripts\06-deployments\get-deployment-status.bat --deployment java-api-server --timeout 300
```

## get-deployment-yaml

Get deployment yaml.

`k get deploy {deployment} -o yaml`

```
scripts/06-deployments/get-deployment-yaml.sh --deployment java-api-server
scripts\06-deployments\get-deployment-yaml.bat --deployment java-api-server
```

## get-deployments

Get deployments.

`k get deployments -o wide`

```
scripts/06-deployments/get-deployments.sh
scripts\06-deployments\get-deployments.bat
```

## get-destination-rule-tls

Get destination rule tls.

`k get destinationrules -o yaml`

```
scripts/23-mtls/get-destination-rule-tls.sh
scripts\23-mtls\get-destination-rule-tls.bat
```

## get-destination-rules

Get destination rules.

`k get destinationrules`

```
scripts/21-istio-routing/get-destination-rules.sh
scripts\21-istio-routing\get-destination-rules.bat
```

## get-docker-containers

Get docker containers.

`docker ps -a`

```
scripts/17-docker/get-docker-containers.sh
scripts\17-docker\get-docker-containers.bat
```

## get-docker-disk-usage

Get docker disk usage.

`docker system df`

```
scripts/17-docker/get-docker-disk-usage.sh
scripts\17-docker\get-docker-disk-usage.bat
```

## get-docker-images

Get docker images.

`docker images`

```
scripts/17-docker/get-docker-images.sh
scripts\17-docker\get-docker-images.bat
```

## get-docker-networks

Get docker networks.

`docker network ls`

```
scripts/17-docker/get-docker-networks.sh
scripts\17-docker\get-docker-networks.bat
```

## get-docker-status

Get docker status.

`docker info`

```
scripts/17-docker/get-docker-status.sh
scripts\17-docker\get-docker-status.bat
```

## get-docker-version

Get docker version.

`docker version`

```
scripts/17-docker/get-docker-version.sh
scripts\17-docker\get-docker-version.bat
```

## get-effective-permissions

Get effective permissions.

`k auth can-i --list`

```
scripts/15-rbac/get-effective-permissions.sh
scripts\15-rbac\get-effective-permissions.bat
```

## get-endpoint-slices

Get endpoint slices.

`k get endpointslices -o wide`

```
scripts/10-services/get-endpoint-slices.sh
scripts\10-services\get-endpoint-slices.bat
```

## get-failed-events

Get failed events.

`k get events --field-selector reason=Failed`

```
scripts/09-errors/get-failed-events.sh
scripts\09-errors\get-failed-events.bat
```

## get-failed-jobs

Get failed jobs.

`k get jobs -o json`

```
scripts/06-deployments/get-failed-jobs.sh
scripts\06-deployments\get-failed-jobs.bat
```

## get-failed-pods

Get failed pods.

`k get pods --field-selector status.phase=Failed`

```
scripts/07-pods/get-failed-pods.sh
scripts\07-pods\get-failed-pods.bat
```

## get-gateway-classes

Get gateway classes.

`k get gatewayclasses -o wide`

```
scripts/11-networking/get-gateway-classes.sh
scripts\11-networking\get-gateway-classes.bat
```

## get-gateways

Get gateways.

`k get gateways.gateway.networking.k8s.io -o wide`

```
scripts/11-networking/get-gateways.sh
scripts\11-networking\get-gateways.bat
```

## get-grafana-errors

Get grafana errors.

`k get events --field-selector type=Warning`

```
scripts/35-grafana/get-grafana-errors.sh
scripts\35-grafana\get-grafana-errors.bat
```

## get-grafana-logs

Get grafana logs.

`k logs deployment/grafana`

```
scripts/35-grafana/get-grafana-logs.sh
scripts\35-grafana\get-grafana-logs.bat
```

## get-grafana-pods

Get grafana pods.

`k get pods`

```
scripts/35-grafana/get-grafana-pods.sh
scripts\35-grafana\get-grafana-pods.bat
```

## get-grafana-service

Get grafana service.

`k get svc grafana`

```
scripts/35-grafana/get-grafana-service.sh
scripts\35-grafana\get-grafana-service.bat
```

## get-grafana-status

Get grafana status.

`k get deployment grafana`

```
scripts/35-grafana/get-grafana-status.sh
scripts\35-grafana\get-grafana-status.bat
```

## get-helm-chart-versions

Get helm chart versions.

`helm search repo {chart} --versions`

```
scripts/16-helm/get-helm-chart-versions.sh --chart ./helm/java-application
scripts\16-helm\get-helm-chart-versions.bat --chart ./helm/java-application
```

## get-helm-default-values

Get helm default values.

`helm show values {chart}`

```
scripts/16-helm/get-helm-default-values.sh --chart ./helm/java-application
scripts\16-helm\get-helm-default-values.bat --chart ./helm/java-application
```

## get-helm-release-history

Get helm release history.

`h history {release}`

```
scripts/16-helm/get-helm-release-history.sh --release example
scripts\16-helm\get-helm-release-history.bat --release example
```

## get-helm-release-status

Get helm release status.

`h status {release}`

```
scripts/16-helm/get-helm-release-status.sh --release example
scripts\16-helm\get-helm-release-status.bat --release example
```

## get-helm-version

Get helm version.

`helm version`

```
scripts/16-helm/get-helm-version.sh
scripts\16-helm\get-helm-version.bat
```

## get-host-network-pods

Get host network pods.

`@audit host-network-pods`

```
scripts/41-security/get-host-network-pods.sh
scripts\41-security\get-host-network-pods.bat
```

## get-host-path-volumes

Get host path volumes.

`@audit host-path-volumes`

```
scripts/41-security/get-host-path-volumes.sh
scripts\41-security\get-host-path-volumes.bat
```

## get-hpa

Get hpa.

`k get hpa`

```
scripts/33-autoscaling/get-hpa.sh
scripts\33-autoscaling\get-hpa.bat
```

## get-http-routes

Get http routes.

`k get httproutes`

```
scripts/21-istio-routing/get-http-routes.sh
scripts\21-istio-routing\get-http-routes.bat
```

## get-image-digest

Get image digest.

`docker image inspect --format={{.RepoDigests}} {image}:{tag}`

```
scripts/17-docker/get-image-digest.sh --image nginx --tag 1.27.5
scripts\17-docker\get-image-digest.bat --image nginx --tag 1.27.5
```

## get-image-pull-errors

Get image pull errors.

`k get pods -o json`

```
scripts/07-pods/get-image-pull-errors.sh
scripts\07-pods\get-image-pull-errors.bat
```

## get-ingress

Get ingress.

`k get ingress -o wide`

```
scripts/11-networking/get-ingress.sh
scripts\11-networking\get-ingress.bat
```

## get-ingress-classes

Get ingress classes.

`k get ingressclasses -o wide`

```
scripts/11-networking/get-ingress-classes.sh
scripts\11-networking\get-ingress-classes.bat
```

## get-ingress-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs deployment/istio-ingress`

```
scripts/08-logs/get-ingress-logs.sh
scripts\08-logs\get-ingress-logs.bat
```

## get-init-container-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs {pod} -c {container}`

```
scripts/08-logs/get-init-container-logs.sh --container example --pod api-123
scripts\08-logs\get-init-container-logs.bat --container example --pod api-123
```

## get-issuers

Get issuers.

`k get issuers`

```
scripts/38-certificates/get-issuers.sh
scripts\38-certificates\get-issuers.bat
```

## get-istio-certificates

Get istio certificates.

`i proxy-config secret {pod}`

```
scripts/20-istio/get-istio-certificates.sh --pod api-123
scripts\20-istio\get-istio-certificates.bat --pod api-123
```

## get-istio-chart-versions

Get istio chart versions.

`helm search repo istio/istiod --versions`

```
scripts/20-istio/get-istio-chart-versions.sh
scripts\20-istio\get-istio-chart-versions.bat
```

## get-istio-clusters

Get istio clusters.

`i proxy-config clusters {pod}`

```
scripts/20-istio/get-istio-clusters.sh --pod api-123
scripts\20-istio\get-istio-clusters.bat --pod api-123
```

## get-istio-components

Get istio components.

`k get pods -n istio-system`

```
scripts/20-istio/get-istio-components.sh
scripts\20-istio\get-istio-components.bat
```

## get-istio-crds

Get istio crds.

`k get crd -l app=istio`

```
scripts/20-istio/get-istio-crds.sh
scripts\20-istio\get-istio-crds.bat
```

## get-istio-endpoints

Get istio endpoints.

`i proxy-config endpoints {pod}`

```
scripts/20-istio/get-istio-endpoints.sh --pod api-123
scripts\20-istio\get-istio-endpoints.bat --pod api-123
```

## get-istio-errors

Get istio errors.

`k get events -n istio-system --field-selector type=Warning`

```
scripts/20-istio/get-istio-errors.sh
scripts\20-istio\get-istio-errors.bat
```

## get-istio-gateway

Get istio gateway.

`k get gateway.networking.istio.io {name}`

```
scripts/21-istio-routing/get-istio-gateway.sh --name sample
scripts\21-istio-routing\get-istio-gateway.bat --name sample
```

## get-istio-gateways

Get istio gateways.

`k get gateways.networking.istio.io`

```
scripts/21-istio-routing/get-istio-gateways.sh
scripts\21-istio-routing\get-istio-gateways.bat
```

## get-istio-listeners

Get istio listeners.

`i proxy-config listeners {pod}`

```
scripts/20-istio/get-istio-listeners.sh --pod api-123
scripts\20-istio\get-istio-listeners.bat --pod api-123
```

## get-istio-proxies

Get istio proxies.

`i proxy-status`

```
scripts/20-istio/get-istio-proxies.sh
scripts\20-istio\get-istio-proxies.bat
```

## get-istio-proxy-config

Get istio proxy config.

`i proxy-config all {pod}`

```
scripts/20-istio/get-istio-proxy-config.sh --pod api-123
scripts\20-istio\get-istio-proxy-config.bat --pod api-123
```

## get-istio-proxy-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs {pod} -c istio-proxy`

```
scripts/08-logs/get-istio-proxy-logs.sh --pod api-123
scripts\08-logs\get-istio-proxy-logs.bat --pod api-123
```

## get-istio-proxy-status

Get istio proxy status.

`i proxy-status`

```
scripts/20-istio/get-istio-proxy-status.sh
scripts\20-istio\get-istio-proxy-status.bat
```

## get-istio-revisions

Get istio revisions.

`k get deployment -A -L istio.io/rev -l app=istiod`

```
scripts/20-istio/get-istio-revisions.sh
scripts\20-istio\get-istio-revisions.bat
```

## get-istio-routes

Get istio routes.

`i proxy-config routes {pod}`

```
scripts/20-istio/get-istio-routes.sh --pod api-123
scripts\20-istio\get-istio-routes.bat --pod api-123
```

## get-istio-status

Get istio status.

`i proxy-status`

```
scripts/20-istio/get-istio-status.sh
scripts\20-istio\get-istio-status.bat
```

## get-istio-version

Get istio version.

`i version`

```
scripts/20-istio/get-istio-version.sh
scripts\20-istio\get-istio-version.bat
```

## get-java-application-errors

Get application errors.

`k logs {pod}`

```
scripts/08-logs/get-java-application-errors.sh --pod api-123
scripts\08-logs\get-java-application-errors.bat --pod api-123
```

## get-java-application-logs

Get java application logs.

`k logs deploy/{deployment}`

```
scripts/30-java-deploy/get-java-application-logs.sh --deployment java-api-server
scripts\30-java-deploy\get-java-application-logs.bat --deployment java-api-server
```

## get-java-application-status

Get java application status.

`k get deploy {deployment}`

```
scripts/30-java-deploy/get-java-application-status.sh --deployment java-api-server
scripts\30-java-deploy\get-java-application-status.bat --deployment java-api-server
```

## get-java-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs deployment/{deployment}`

```
scripts/08-logs/get-java-logs.sh --deployment java-api-server
scripts\08-logs\get-java-logs.bat --deployment java-api-server
```

## get-jobs

Get jobs.

`k get jobs -o wide`

```
scripts/06-deployments/get-jobs.sh
scripts\06-deployments\get-jobs.bat
```

## get-keda-errors

Get keda errors.

`k get events --field-selector type=Warning`

```
scripts/32-keda/get-keda-errors.sh
scripts\32-keda\get-keda-errors.bat
```

## get-keda-logs

Get keda logs.

`k logs deployment/keda-operator`

```
scripts/32-keda/get-keda-logs.sh
scripts\32-keda\get-keda-logs.bat
```

## get-keda-metrics

Get keda metrics.

`k get --raw=/apis/external.metrics.k8s.io/v1beta1`

```
scripts/32-keda/get-keda-metrics.sh
scripts\32-keda\get-keda-metrics.bat
```

## get-keda-metrics-server

Get keda metrics server.

`k get apiservice v1beta1.external.metrics.k8s.io`

```
scripts/32-keda/get-keda-metrics-server.sh
scripts\32-keda\get-keda-metrics-server.bat
```

## get-keda-operator-status

Get keda operator status.

`k get deploy keda-operator -n keda`

```
scripts/32-keda/get-keda-operator-status.sh
scripts\32-keda\get-keda-operator-status.bat
```

## get-keda-pods

Get keda pods.

`k get pods`

```
scripts/32-keda/get-keda-pods.sh
scripts\32-keda\get-keda-pods.bat
```

## get-keda-service

Get keda service.

`k get svc keda-operator`

```
scripts/32-keda/get-keda-service.sh
scripts\32-keda\get-keda-service.bat
```

## get-keda-status

Get keda status.

`k get deployment keda-operator`

```
scripts/32-keda/get-keda-status.sh
scripts\32-keda\get-keda-status.bat
```

## get-keda-webhook-status

Get keda webhook status.

`k get validatingwebhookconfigurations`

```
scripts/32-keda/get-keda-webhook-status.sh
scripts\32-keda\get-keda-webhook-status.bat
```

## get-keycloak-errors

Inspect the identity namespace, including other workloads sharing it.

`k get events --field-selector type=Warning`

```
scripts/24-keycloak/get-keycloak-errors.sh
scripts\24-keycloak\get-keycloak-errors.bat
```

## get-keycloak-logs

Get keycloak logs.

`k logs deployment/keycloak`

```
scripts/24-keycloak/get-keycloak-logs.sh
scripts\24-keycloak\get-keycloak-logs.bat
```

## get-keycloak-pods

Inspect the identity namespace, including other workloads sharing it.

`k get pods`

```
scripts/24-keycloak/get-keycloak-pods.sh
scripts\24-keycloak\get-keycloak-pods.bat
```

## get-keycloak-service

Get keycloak service.

`k get svc keycloak`

```
scripts/24-keycloak/get-keycloak-service.sh
scripts\24-keycloak\get-keycloak-service.bat
```

## get-keycloak-status

Get keycloak status.

`k get deployment keycloak`

```
scripts/24-keycloak/get-keycloak-status.sh
scripts\24-keycloak\get-keycloak-status.bat
```

## get-kiali-errors

Get kiali errors.

`k get events --field-selector type=Warning`

```
scripts/36-kiali/get-kiali-errors.sh
scripts\36-kiali\get-kiali-errors.bat
```

## get-kiali-logs

Get kiali logs.

`k logs deployment/kiali`

```
scripts/36-kiali/get-kiali-logs.sh
scripts\36-kiali\get-kiali-logs.bat
```

## get-kiali-pods

Get kiali pods.

`k get pods`

```
scripts/36-kiali/get-kiali-pods.sh
scripts\36-kiali\get-kiali-pods.bat
```

## get-kiali-service

Get kiali service.

`k get svc kiali`

```
scripts/36-kiali/get-kiali-service.sh
scripts\36-kiali\get-kiali-service.bat
```

## get-kiali-status

Get kiali status.

`k get deployment kiali`

```
scripts/36-kiali/get-kiali-status.sh
scripts\36-kiali\get-kiali-status.bat
```

## get-kind-cluster-status

Get kind cluster status.

`kubectl --context kind-{cluster} get nodes`

```
scripts/18-kind/get-kind-cluster-status.sh --cluster demo
scripts\18-kind\get-kind-cluster-status.bat --cluster demo
```

## get-kind-nodes

Get kind nodes.

`kind get nodes --name {cluster}`

```
scripts/18-kind/get-kind-nodes.sh --cluster demo
scripts\18-kind\get-kind-nodes.bat --cluster demo
```

## get-mtls-status

Get mtls status.

`k get peerauthentications -A`

```
scripts/23-mtls/get-mtls-status.sh
scripts\23-mtls\get-mtls-status.bat
```

## get-namespace-errors

Get namespace errors.

`k get events --field-selector type=Warning`

```
scripts/04-namespaces/get-namespace-errors.sh
scripts\04-namespaces\get-namespace-errors.bat
```

## get-namespace-events

Get namespace events.

`k get events`

```
scripts/04-namespaces/get-namespace-events.sh
scripts\04-namespaces\get-namespace-events.bat
```

## get-namespace-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs -l {selector} --prefix`

```
scripts/08-logs/get-namespace-logs.sh --selector app=api
scripts\08-logs\get-namespace-logs.bat --selector app=api
```

## get-namespace-quota

Get namespace quota.

`k get resourcequota`

```
scripts/04-namespaces/get-namespace-quota.sh
scripts\04-namespaces\get-namespace-quota.bat
```

## get-namespace-resources

Get namespace resources.

`k get all`

```
scripts/04-namespaces/get-namespace-resources.sh
scripts\04-namespaces\get-namespace-resources.bat
```

## get-namespace-status

Get namespace status.

`k get ns {namespace}`

```
scripts/04-namespaces/get-namespace-status.sh --namespace demo
scripts\04-namespaces\get-namespace-status.bat --namespace demo
```

## get-namespace-usage

Get namespace usage.

`k top pods`

```
scripts/04-namespaces/get-namespace-usage.sh
scripts\04-namespaces\get-namespace-usage.bat
```

## get-network-policies

Get network policies.

`k get networkpolicies -o wide`

```
scripts/11-networking/get-network-policies.sh
scripts\11-networking\get-network-policies.bat
```

## get-node-capacity

Get node capacity.

`k get node {node} -o jsonpath={.status.capacity}`

```
scripts/05-nodes/get-node-capacity.sh --node demo-worker
scripts\05-nodes\get-node-capacity.bat --node demo-worker
```

## get-node-conditions

Get node conditions.

`k get node {node} -o jsonpath={.status.conditions}`

```
scripts/05-nodes/get-node-conditions.sh --node demo-worker
scripts\05-nodes\get-node-conditions.bat --node demo-worker
```

## get-node-details

Get node details.

`k get node {node} -o wide`

```
scripts/05-nodes/get-node-details.sh --node demo-worker
scripts\05-nodes\get-node-details.bat --node demo-worker
```

## get-node-events

Get node events.

`k get events -A --field-selector involvedObject.name={node}`

```
scripts/05-nodes/get-node-events.sh --node demo-worker
scripts\05-nodes\get-node-events.bat --node demo-worker
```

## get-node-labels

Get node labels.

`k get node {node} --show-labels`

```
scripts/05-nodes/get-node-labels.sh --node demo-worker
scripts\05-nodes\get-node-labels.bat --node demo-worker
```

## get-node-pods

Get node pods.

`k get pods -A --field-selector spec.nodeName={node}`

```
scripts/05-nodes/get-node-pods.sh --node demo-worker
scripts\05-nodes\get-node-pods.bat --node demo-worker
```

## get-node-status

Get node status.

`k get node {node}`

```
scripts/05-nodes/get-node-status.sh --node demo-worker
scripts\05-nodes\get-node-status.bat --node demo-worker
```

## get-node-taints

Get node taints.

`k get node {node} -o jsonpath={.spec.taints}`

```
scripts/05-nodes/get-node-taints.sh --node demo-worker
scripts\05-nodes\get-node-taints.bat --node demo-worker
```

## get-node-usage

Get node usage.

`k top node {node}`

```
scripts/05-nodes/get-node-usage.sh --node demo-worker
scripts\05-nodes\get-node-usage.bat --node demo-worker
```

## get-nodes

Get nodes.

`k get nodes -o wide`

```
scripts/05-nodes/get-nodes.sh
scripts\05-nodes\get-nodes.bat
```

## get-oom-killed-pods

Get oom killed pods.

`k get pods -o json`

```
scripts/07-pods/get-oom-killed-pods.sh
scripts\07-pods\get-oom-killed-pods.bat
```

## get-peer-authentication

Get peer authentication.

`k get peerauthentications`

```
scripts/22-istio-security/get-peer-authentication.sh
scripts\22-istio-security\get-peer-authentication.bat
```

## get-pending-pods

Get pending pods.

`k get pods --field-selector status.phase=Pending`

```
scripts/07-pods/get-pending-pods.sh
scripts\07-pods\get-pending-pods.bat
```

## get-persistent-volume-claims

Get persistent volume claims.

`k get pvc -o wide`

```
scripts/12-storage/get-persistent-volume-claims.sh
scripts\12-storage\get-persistent-volume-claims.bat
```

## get-persistent-volumes

Get persistent volumes.

`k get pv -o wide`

```
scripts/12-storage/get-persistent-volumes.sh
scripts\12-storage\get-persistent-volumes.bat
```

## get-pod-conditions

Get pod conditions.

`k get pod {pod} -o jsonpath={.status.conditions}`

```
scripts/07-pods/get-pod-conditions.sh --pod api-123
scripts\07-pods\get-pod-conditions.bat --pod api-123
```

## get-pod-containers

Get pod containers.

`k get pod {pod} -o jsonpath={.spec.containers[*].name}`

```
scripts/07-pods/get-pod-containers.sh --pod api-123
scripts\07-pods\get-pod-containers.bat --pod api-123
```

## get-pod-details

Get pod details.

`k get pod {pod} -o wide`

```
scripts/07-pods/get-pod-details.sh --pod api-123
scripts\07-pods\get-pod-details.bat --pod api-123
```

## get-pod-disruption-budgets

Get pod disruption budgets.

`k get pdb -o wide`

```
scripts/06-deployments/get-pod-disruption-budgets.sh
scripts\06-deployments\get-pod-disruption-budgets.bat
```

## get-pod-errors

Get pod errors.

`k get events --field-selector type=Warning,involvedObject.name={pod}`

```
scripts/07-pods/get-pod-errors.sh --pod api-123
scripts\07-pods\get-pod-errors.bat --pod api-123
```

## get-pod-events

Get pod events.

`k get events --field-selector involvedObject.name={pod}`

```
scripts/07-pods/get-pod-events.sh --pod api-123
scripts\07-pods\get-pod-events.bat --pod api-123
```

## get-pod-images

Get pod images.

`k get pod {pod} -o jsonpath={.spec.containers[*].image}`

```
scripts/07-pods/get-pod-images.sh --pod api-123
scripts\07-pods\get-pod-images.bat --pod api-123
```

## get-pod-ip

Get pod ip.

`k get pod {pod} -o jsonpath={.status.podIP}`

```
scripts/07-pods/get-pod-ip.sh --pod api-123
scripts\07-pods\get-pod-ip.bat --pod api-123
```

## get-pod-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs {pod}`

```
scripts/08-logs/get-pod-logs.sh --pod api-123
scripts\08-logs\get-pod-logs.bat --pod api-123
```

## get-pod-monitors

Get pod monitors.

`k get podmonitors`

```
scripts/34-prometheus/get-pod-monitors.sh
scripts\34-prometheus\get-pod-monitors.bat
```

## get-pod-node

Get pod node.

`k get pod {pod} -o jsonpath={.spec.nodeName}`

```
scripts/07-pods/get-pod-node.sh --pod api-123
scripts\07-pods\get-pod-node.bat --pod api-123
```

## get-pod-ports

Get pod ports.

`k get pod {pod} -o jsonpath={.spec.containers[*].ports}`

```
scripts/07-pods/get-pod-ports.sh --pod api-123
scripts\07-pods\get-pod-ports.bat --pod api-123
```

## get-pod-probes

Get pod probes.

`k get pod {pod} -o jsonpath={.spec.containers[*].readinessProbe}`

```
scripts/07-pods/get-pod-probes.sh --pod api-123
scripts\07-pods\get-pod-probes.bat --pod api-123
```

## get-pod-resource-usage

Get pod resource usage.

`k top pod {pod} --containers`

```
scripts/07-pods/get-pod-resource-usage.sh --pod api-123
scripts\07-pods\get-pod-resource-usage.bat --pod api-123
```

## get-pod-restarts

Get pod restarts.

`k get pod {pod} -o jsonpath={.status.containerStatuses[*].restartCount}`

```
scripts/07-pods/get-pod-restarts.sh --pod api-123
scripts\07-pods\get-pod-restarts.bat --pod api-123
```

## get-pod-security-context

Get pod security context.

`k get pod {pod} -o jsonpath={.spec.securityContext}`

```
scripts/07-pods/get-pod-security-context.sh --pod api-123
scripts\07-pods\get-pod-security-context.bat --pod api-123
```

## get-pod-service-account

Get pod service account.

`k get pod {pod} -o jsonpath={.spec.serviceAccountName}`

```
scripts/07-pods/get-pod-service-account.sh --pod api-123
scripts\07-pods\get-pod-service-account.bat --pod api-123
```

## get-pod-status

Get pod status.

`k get pod {pod}`

```
scripts/07-pods/get-pod-status.sh --pod api-123
scripts\07-pods\get-pod-status.bat --pod api-123
```

## get-pod-termination-reasons

Get pod termination reasons.

`k get pod {pod} -o jsonpath={.status.containerStatuses[*].lastState}`

```
scripts/07-pods/get-pod-termination-reasons.sh --pod api-123
scripts\07-pods\get-pod-termination-reasons.bat --pod api-123
```

## get-pod-volume-mounts

Get pod volume mounts.

`k get pod {pod} -o jsonpath={.spec.containers[*].volumeMounts}`

```
scripts/07-pods/get-pod-volume-mounts.sh --pod api-123
scripts\07-pods\get-pod-volume-mounts.bat --pod api-123
```

## get-pod-yaml

Get pod yaml.

`k get pod {pod} -o yaml`

```
scripts/07-pods/get-pod-yaml.sh --pod api-123
scripts\07-pods\get-pod-yaml.bat --pod api-123
```

## get-pods

Get pods.

`k get pods -o wide`

```
scripts/07-pods/get-pods.sh
scripts\07-pods\get-pods.bat
```

## get-pods-without-limits

Get pods without limits.

`@audit pods-without-limits`

```
scripts/41-security/get-pods-without-limits.sh
scripts\41-security\get-pods-without-limits.bat
```

## get-pods-without-probes

Get pods without probes.

`@audit pods-without-probes`

```
scripts/41-security/get-pods-without-probes.sh
scripts\41-security\get-pods-without-probes.bat
```

## get-postgresql-connections

Get postgresql connections.

`k exec postgresql-0 -- psql -U keycloak -d keycloak -c select count(*) from pg_stat_activity`

```
scripts/28-postgresql/get-postgresql-connections.sh
scripts\28-postgresql\get-postgresql-connections.bat
```

## get-postgresql-errors

Get postgresql errors.

`k get events --field-selector type=Warning`

```
scripts/28-postgresql/get-postgresql-errors.sh
scripts\28-postgresql\get-postgresql-errors.bat
```

## get-postgresql-logs

Get postgresql logs.

`k logs sts/postgresql`

```
scripts/28-postgresql/get-postgresql-logs.sh
scripts\28-postgresql\get-postgresql-logs.bat
```

## get-postgresql-pods

Get postgresql pods.

`k get pods -l app=postgresql`

```
scripts/28-postgresql/get-postgresql-pods.sh
scripts\28-postgresql\get-postgresql-pods.bat
```

## get-postgresql-service

Get postgresql service.

`k get svc postgresql`

```
scripts/28-postgresql/get-postgresql-service.sh
scripts\28-postgresql\get-postgresql-service.bat
```

## get-postgresql-status

Get postgresql status.

`k get sts postgresql`

```
scripts/28-postgresql/get-postgresql-status.sh
scripts\28-postgresql\get-postgresql-status.bat
```

## get-postgresql-storage

Get postgresql storage.

`k get pvc`

```
scripts/28-postgresql/get-postgresql-storage.sh
scripts\28-postgresql\get-postgresql-storage.bat
```

## get-previous-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

`k logs {pod} --previous`

```
scripts/08-logs/get-previous-logs.sh --pod api-123
scripts\08-logs\get-previous-logs.bat --pod api-123
```

## get-privileged-pods

Get privileged pods.

`@audit privileged-pods`

```
scripts/41-security/get-privileged-pods.sh
scripts\41-security\get-privileged-pods.bat
```

## get-profile

Show non-sensitive environment settings and resolved namespace.

`@profile`

```
scripts/01-configuration/get-profile.sh
scripts\01-configuration\get-profile.bat
```

## get-prometheus-alerts

Get prometheus alerts.

`curl -fsS {prometheus}/api/v1/alerts`

```
scripts/34-prometheus/get-prometheus-alerts.sh --prometheus http://127.0.0.1:9090
scripts\34-prometheus\get-prometheus-alerts.bat --prometheus http://127.0.0.1:9090
```

## get-prometheus-metrics

Get prometheus metrics.

`curl -fsS {prometheus}/api/v1/label/__name__/values`

```
scripts/34-prometheus/get-prometheus-metrics.sh --prometheus http://127.0.0.1:9090
scripts\34-prometheus\get-prometheus-metrics.bat --prometheus http://127.0.0.1:9090
```

## get-prometheus-rules

Get prometheus rules.

`curl -fsS {prometheus}/api/v1/rules`

```
scripts/34-prometheus/get-prometheus-rules.sh --prometheus http://127.0.0.1:9090
scripts\34-prometheus\get-prometheus-rules.bat --prometheus http://127.0.0.1:9090
```

## get-prometheus-status

Get prometheus status.

`k get prometheus`

```
scripts/34-prometheus/get-prometheus-status.sh
scripts\34-prometheus\get-prometheus-status.bat
```

## get-prometheus-targets

Get prometheus targets.

`curl -fsS {prometheus}/api/v1/targets`

```
scripts/34-prometheus/get-prometheus-targets.sh --prometheus http://127.0.0.1:9090
scripts\34-prometheus\get-prometheus-targets.bat --prometheus http://127.0.0.1:9090
```

## get-proxy-certificates

Get proxy certificates.

`i proxy-config secret {pod}`

```
scripts/23-mtls/get-proxy-certificates.sh --pod api-123
scripts\23-mtls\get-proxy-certificates.bat --pod api-123
```

## get-recent-errors

Get recent errors.

`k logs {pod}`

```
scripts/08-logs/get-recent-errors.sh --pod api-123
scripts\08-logs\get-recent-errors.bat --pod api-123
```

## get-replicasets

Get replicasets.

`k get replicasets -o wide`

```
scripts/06-deployments/get-replicasets.sh
scripts\06-deployments\get-replicasets.bat
```

## get-request-authentication

Get request authentication.

`k get requestauthentications`

```
scripts/22-istio-security/get-request-authentication.sh
scripts\22-istio-security\get-request-authentication.bat
```

## get-resource-metrics

Get resource metrics.

`k top pods`

```
scripts/33-autoscaling/get-resource-metrics.sh
scripts\33-autoscaling\get-resource-metrics.bat
```

## get-restart-history

Get restart history.

`k get pods -o custom-columns=NAME:.metadata.name,RESTARTS:.status.containerStatuses[*].restartCount,REASON:.status.containerStatuses[*].lastState.terminated.reason`

```
scripts/09-errors/get-restart-history.sh
scripts\09-errors\get-restart-history.bat
```

## get-role-bindings

Get role bindings.

`k get rolebindings -o wide`

```
scripts/15-rbac/get-role-bindings.sh
scripts\15-rbac\get-role-bindings.bat
```

## get-roles

Get roles.

`k get roles -o wide`

```
scripts/15-rbac/get-roles.sh
scripts\15-rbac\get-roles.bat
```

## get-root-containers

Get root containers.

`@audit root-containers`

```
scripts/41-security/get-root-containers.sh
scripts\41-security\get-root-containers.bat
```

## get-running-pods

Get running pods.

`k get pods --field-selector status.phase=Running`

```
scripts/07-pods/get-running-pods.sh
scripts\07-pods\get-running-pods.bat
```

## get-scaled-jobs

Get scaled jobs.

`k get scaledjobs`

```
scripts/32-keda/get-scaled-jobs.sh
scripts\32-keda\get-scaled-jobs.bat
```

## get-scaled-objects

Get scaled objects.

`k get scaledobjects`

```
scripts/32-keda/get-scaled-objects.sh
scripts\32-keda\get-scaled-objects.bat
```

## get-script-help

Get script help.

`@help {name}`

```
scripts/46-demos/get-script-help.sh --name sample
scripts\46-demos\get-script-help.bat --name sample
```

## get-secret-keys

Get secret keys.

`k describe secret {name}`

```
scripts/14-secrets/get-secret-keys.sh --name sample
scripts\14-secrets\get-secret-keys.bat --name sample
```

## get-secret-metadata

Get secret metadata.

`k describe secret {name}`

```
scripts/14-secrets/get-secret-metadata.sh --name sample
scripts\14-secrets\get-secret-metadata.bat --name sample
```

## get-secrets

Show secret names and types only. JSON wraps the redacted table.

`k get secrets -o custom-columns=NAME:.metadata.name,TYPE:.type`

```
scripts/14-secrets/get-secrets.sh
scripts\14-secrets\get-secrets.bat
```

## get-service-accounts

Get service accounts.

`k get sa -o wide`

```
scripts/15-rbac/get-service-accounts.sh
scripts\15-rbac\get-service-accounts.bat
```

## get-service-endpoints

Get service endpoints.

`k get endpointslice -l kubernetes.io/service-name={service} -o wide`

```
scripts/10-services/get-service-endpoints.sh --service java-api-server
scripts\10-services\get-service-endpoints.bat --service java-api-server
```

## get-service-entrys

Get service entrys.

`k get serviceentries`

```
scripts/21-istio-routing/get-service-entrys.sh
scripts\21-istio-routing\get-service-entrys.bat
```

## get-service-external-ip

Get service external ip.

`k get svc {service} -o jsonpath={.status.loadBalancer.ingress}`

```
scripts/10-services/get-service-external-ip.sh --service java-api-server
scripts\10-services\get-service-external-ip.bat --service java-api-server
```

## get-service-monitors

Get service monitors.

`k get servicemonitors`

```
scripts/34-prometheus/get-service-monitors.sh
scripts\34-prometheus\get-service-monitors.bat
```

## get-service-ports

Get service ports.

`k get svc {service} -o jsonpath={.spec.ports}`

```
scripts/10-services/get-service-ports.sh --service java-api-server
scripts\10-services\get-service-ports.bat --service java-api-server
```

## get-service-selectors

Get service selectors.

`k get svc {service} -o jsonpath={.spec.selector}`

```
scripts/10-services/get-service-selectors.sh --service java-api-server
scripts\10-services\get-service-selectors.bat --service java-api-server
```

## get-service-status

Get service status.

`k get svc {service}`

```
scripts/10-services/get-service-status.sh --service java-api-server
scripts\10-services\get-service-status.bat --service java-api-server
```

## get-services

Get services.

`k get services -o wide`

```
scripts/10-services/get-services.sh
scripts\10-services\get-services.bat
```

## get-statefulsets

Get statefulsets.

`k get statefulsets -o wide`

```
scripts/06-deployments/get-statefulsets.sh
scripts\06-deployments\get-statefulsets.bat
```

## get-storage-classes

Get storage classes.

`k get storageclasses -o wide`

```
scripts/12-storage/get-storage-classes.sh
scripts\12-storage\get-storage-classes.bat
```

## get-terminating-pods

Get terminating pods.

`k get pods -o json`

```
scripts/07-pods/get-terminating-pods.sh
scripts\07-pods\get-terminating-pods.bat
```

## get-termination-reasons

Get pod termination reasons.

`k get pod {pod} -o jsonpath={.status.containerStatuses[*].lastState}`

```
scripts/07-pods/get-termination-reasons.sh --pod api-123
scripts\07-pods\get-termination-reasons.bat --pod api-123
```

## get-trigger-authentication

Get trigger authentication.

`k get triggerauthentications`

```
scripts/32-keda/get-trigger-authentication.sh
scripts\32-keda\get-trigger-authentication.bat
```

## get-unbound-volumes

Get unbound volumes.

`k get pv -o json`

```
scripts/12-storage/get-unbound-volumes.sh
scripts\12-storage\get-unbound-volumes.bat
```

## get-unhealthy-pods

Get unhealthy pods.

`k get pods -o json`

```
scripts/07-pods/get-unhealthy-pods.sh
scripts\07-pods\get-unhealthy-pods.bat
```

## get-virtual-services

Get virtual services.

`k get virtualservices`

```
scripts/21-istio-routing/get-virtual-services.sh
scripts\21-istio-routing\get-virtual-services.bat
```

## get-volume-snapshots

Get volume snapshots.

`k get volumesnapshots -o wide`

```
scripts/12-storage/get-volume-snapshots.sh
scripts\12-storage\get-volume-snapshots.bat
```

## get-warning-events

Get warning events.

`k get events --field-selector type=Warning`

```
scripts/09-errors/get-warning-events.sh
scripts\09-errors\get-warning-events.bat
```

## get-workload-identity

Get workload identity.

`k get pod {pod} -o jsonpath={.spec.serviceAccountName}`

```
scripts/23-mtls/get-workload-identity.sh --pod api-123
scripts\23-mtls\get-workload-identity.bat --pod api-123
```

## import-image-archives

Import image archives.

`docker load -i {file}`

```
scripts/47-airgap/import-image-archives.sh --file resource.yaml --dry-run
scripts\47-airgap\import-image-archives.bat --file resource.yaml --dry-run
```

## inspect-docker-image

Inspect docker image.

`docker image inspect {image}:{tag}`

```
scripts/17-docker/inspect-docker-image.sh --image nginx --tag 1.27.5
scripts\17-docker\inspect-docker-image.bat --image nginx --tag 1.27.5
```

## install-cert-manager

Manage cert-manager using Helm. Inspect existing releases and managed add-ons first.

`h install cert-manager cert-manager --repo https://charts.jetstack.io --version v1.22.0 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set crds.enabled=true`

```
scripts/38-certificates/install-cert-manager.sh --context kind-demo --timeout 300 --dry-run
scripts\38-certificates\install-cert-manager.bat --context kind-demo --timeout 300 --dry-run
```

## install-grafana

Manage grafana using Helm. Inspect existing releases and managed add-ons first.

`h install grafana grafana --repo https://grafana.github.io/helm-charts --version 10.5.15 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/35-grafana/install-grafana.sh --context kind-demo --timeout 300 --dry-run
scripts\35-grafana\install-grafana.bat --context kind-demo --timeout 300 --dry-run
```

## install-helm-chart

Install helm chart.

`h install {release} {chart} --version {chart-version} -f {values} --wait`

```
scripts/16-helm/install-helm-chart.sh --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
scripts\16-helm\install-helm-chart.bat --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
```

## install-istio-base

Manage istio-base using Helm. Inspect existing releases and managed add-ons first.

`h install istio-base base --repo https://istio-release.storage.googleapis.com/charts --version 1.29.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/20-istio/install-istio-base.sh --context kind-demo --timeout 300 --dry-run
scripts\20-istio\install-istio-base.bat --context kind-demo --timeout 300 --dry-run
```

## install-istio-gateway

Manage istio-gateway using Helm. Inspect existing releases and managed add-ons first.

`h install istio-ingress gateway --repo https://istio-release.storage.googleapis.com/charts --version 1.29.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set service.type=ClusterIP`

```
scripts/20-istio/install-istio-gateway.sh --context kind-demo --timeout 300 --dry-run
scripts\20-istio\install-istio-gateway.bat --context kind-demo --timeout 300 --dry-run
```

## install-istio-routing

Manage istio-routing using Helm. Inspect existing releases and managed add-ons first.

`h install istio-routing {root}/helm/istio-routing --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/21-istio-routing/install-istio-routing.sh --context kind-demo --timeout 300 --dry-run
scripts\21-istio-routing\install-istio-routing.bat --context kind-demo --timeout 300 --dry-run
```

## install-istio-security

Manage istio-security using Helm. Inspect existing releases and managed add-ons first.

`h install istio-security {root}/helm/istio-security --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/22-istio-security/install-istio-security.sh --context kind-demo --timeout 300 --dry-run
scripts\22-istio-security\install-istio-security.bat --context kind-demo --timeout 300 --dry-run
```

## install-istiod

Manage istiod using Helm. Inspect existing releases and managed add-ons first.

`h install istiod istiod --repo https://istio-release.storage.googleapis.com/charts --version 1.29.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/20-istio/install-istiod.sh --context kind-demo --timeout 300 --dry-run
scripts\20-istio\install-istiod.bat --context kind-demo --timeout 300 --dry-run
```

## install-java-monitor

Install java monitor.

`k apply -f {root}/manifests/java-monitor.yaml`

```
scripts/34-prometheus/install-java-monitor.sh --context kind-demo --dry-run
scripts\34-prometheus\install-java-monitor.bat --context kind-demo --dry-run
```

## install-keda

Manage keda using Helm. Inspect existing releases and managed add-ons first.

`h install keda keda --repo https://kedacore.github.io/charts --version 2.21.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/32-keda/install-keda.sh --context kind-demo --timeout 300 --dry-run
scripts\32-keda\install-keda.bat --context kind-demo --timeout 300 --dry-run
```

## install-keda-scaling

Manage keda-scaling using Helm. Inspect existing releases and managed add-ons first.

`h install keda-scaling {root}/helm/keda-scaling --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/32-keda/install-keda-scaling.sh --context kind-demo --timeout 300 --dry-run
scripts\32-keda\install-keda-scaling.bat --context kind-demo --timeout 300 --dry-run
```

## install-keycloak

Manage keycloak using Helm. Inspect existing releases and managed add-ons first.

`h install keycloak {root}/helm/keycloak --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/24-keycloak/install-keycloak.sh --context kind-demo --timeout 300 --dry-run
scripts\24-keycloak\install-keycloak.bat --context kind-demo --timeout 300 --dry-run
```

## install-keycloak-realm

Manage keycloak-realm using Helm. Inspect existing releases and managed add-ons first.

`h install keycloak-realm {root}/helm/keycloak-realm --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/25-keycloak-realms/install-keycloak-realm.sh --context kind-demo --timeout 300 --dry-run
scripts\25-keycloak-realms\install-keycloak-realm.bat --context kind-demo --timeout 300 --dry-run
```

## install-kiali

Manage kiali using Helm. Inspect existing releases and managed add-ons first.

`h install kiali kiali-server --repo https://kiali.org/helm-charts --version 2.36.1 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set external_services.prometheus.url=http://prometheus-operated.monitoring.svc:9090`

```
scripts/36-kiali/install-kiali.sh --context kind-demo --timeout 300 --dry-run
scripts\36-kiali\install-kiali.bat --context kind-demo --timeout 300 --dry-run
```

## install-metrics-server

Manage metrics-server using Helm. Inspect existing releases and managed add-ons first.

`h install metrics-server metrics-server --repo https://kubernetes-sigs.github.io/metrics-server --version 3.14.0 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/48-optional-components/install-metrics-server.sh --context kind-demo --timeout 300 --dry-run
scripts\48-optional-components\install-metrics-server.bat --context kind-demo --timeout 300 --dry-run
```

## install-oauth2-proxy

Manage oauth2-proxy using Helm. Inspect existing releases and managed add-ons first.

`h install oauth2-proxy oauth2-proxy --repo https://oauth2-proxy.github.io/manifests --version 10.7.4 --create-namespace --wait --wait-for-jobs --timeout {timeout}s -f {values}`

```
scripts/31-sso/install-oauth2-proxy.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
scripts\31-sso\install-oauth2-proxy.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```

## install-opentelemetry

Manage opentelemetry using Helm. Inspect existing releases and managed add-ons first.

`h install opentelemetry opentelemetry-collector --repo https://open-telemetry.github.io/opentelemetry-helm-charts --version 0.185.0 --create-namespace --wait --wait-for-jobs --timeout {timeout}s -f {values}`

```
scripts/37-tracing/install-opentelemetry.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
scripts\37-tracing\install-opentelemetry.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```

## install-postgresql

Manage postgresql using Helm. Inspect existing releases and managed add-ons first.

`h install postgresql {root}/helm/postgresql --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/28-postgresql/install-postgresql.sh --context kind-demo --timeout 300 --dry-run
scripts\28-postgresql\install-postgresql.bat --context kind-demo --timeout 300 --dry-run
```

## install-prometheus

Manage prometheus using Helm. Inspect existing releases and managed add-ons first.

`h install prometheus kube-prometheus-stack --repo https://prometheus-community.github.io/helm-charts --version 96.11.1 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set grafana.enabled=false`

```
scripts/34-prometheus/install-prometheus.sh --context kind-demo --timeout 300 --dry-run
scripts\34-prometheus\install-prometheus.bat --context kind-demo --timeout 300 --dry-run
```

## install-queue-lab

Start the disposable RabbitMQ broker and publish sixty test messages.

`h install queue-lab {root}/helm/queue-lab --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/32-keda/install-queue-lab.sh --context kind-demo --timeout 300 --dry-run
scripts\32-keda\install-queue-lab.bat --context kind-demo --timeout 300 --dry-run
```

## label-namespace

Label namespace.

`k label namespace {namespace} {label} --overwrite`

```
scripts/04-namespaces/label-namespace.sh --context kind-demo --label team=lab --namespace demo --dry-run
scripts\04-namespaces\label-namespace.bat --context kind-demo --label team=lab --namespace demo --dry-run
```

## label-node

Label node.

`k label node {node} {label} --overwrite`

```
scripts/05-nodes/label-node.sh --context kind-demo --label team=lab --node demo-worker --dry-run
scripts\05-nodes\label-node.bat --context kind-demo --label team=lab --node demo-worker --dry-run
```

## lint-helm-chart

Lint helm chart.

`helm lint {chart}`

```
scripts/16-helm/lint-helm-chart.sh --chart ./helm/java-application
scripts\16-helm\lint-helm-chart.bat --chart ./helm/java-application
```

## list-acr-registries

List acr registries.

`az acr list`

```
scripts/19-azure-aks/list-acr-registries.sh
scripts\19-azure-aks\list-acr-registries.bat
```

## list-acr-repositories

List acr repositories.

`az acr repository list -n {registry}`

```
scripts/19-azure-aks/list-acr-repositories.sh --registry example
scripts\19-azure-aks\list-acr-repositories.bat --registry example
```

## list-acr-tags

List acr tags.

`az acr repository show-tags -n {registry} --repository {image}`

```
scripts/19-azure-aks/list-acr-tags.sh --image nginx --registry example
scripts\19-azure-aks\list-acr-tags.bat --image nginx --registry example
```

## list-aks-clusters

List aks clusters.

`az aks list`

```
scripts/19-azure-aks/list-aks-clusters.sh
scripts\19-azure-aks\list-aks-clusters.bat
```

## list-azure-resource-groups

List azure resource groups.

`az group list`

```
scripts/19-azure-aks/list-azure-resource-groups.sh
scripts\19-azure-aks\list-azure-resource-groups.bat
```

## list-azure-subscriptions

List azure subscriptions.

`az account list`

```
scripts/19-azure-aks/list-azure-subscriptions.sh
scripts\19-azure-aks\list-azure-subscriptions.bat
```

## list-clusters

List clusters.

`kubectl config get-clusters`

```
scripts/03-contexts/list-clusters.sh
scripts\03-contexts\list-clusters.bat
```

## list-contexts

List contexts.

`kubectl config get-contexts`

```
scripts/03-contexts/list-contexts.sh
scripts\03-contexts\list-contexts.bat
```

## list-helm-releases

List helm releases.

`h list`

```
scripts/16-helm/list-helm-releases.sh
scripts\16-helm\list-helm-releases.bat
```

## list-helm-repositories

List helm repositories.

`helm repo list`

```
scripts/16-helm/list-helm-repositories.sh
scripts\16-helm\list-helm-repositories.bat
```

## list-keycloak-clients

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc clients`

```
scripts/25-keycloak-realms/list-keycloak-clients.sh
scripts\25-keycloak-realms\list-keycloak-clients.bat
```

## list-keycloak-groups

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc groups`

```
scripts/25-keycloak-realms/list-keycloak-groups.sh
scripts\25-keycloak-realms\list-keycloak-groups.bat
```

## list-keycloak-realms

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc realms`

```
scripts/25-keycloak-realms/list-keycloak-realms.sh
scripts\25-keycloak-realms\list-keycloak-realms.bat
```

## list-keycloak-roles

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc roles`

```
scripts/25-keycloak-realms/list-keycloak-roles.sh
scripts\25-keycloak-realms\list-keycloak-roles.bat
```

## list-keycloak-users

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc users`

```
scripts/25-keycloak-realms/list-keycloak-users.sh
scripts\25-keycloak-realms\list-keycloak-users.bat
```

## list-kind-clusters

List kind clusters.

`kind get clusters`

```
scripts/18-kind/list-kind-clusters.sh
scripts\18-kind\list-kind-clusters.bat
```

## list-namespaces

List namespaces.

`k get ns`

```
scripts/04-namespaces/list-namespaces.sh
scripts\04-namespaces\list-namespaces.bat
```

## list-postgresql-databases

List postgresql databases.

`k exec postgresql-0 -- psql -U keycloak -l`

```
scripts/28-postgresql/list-postgresql-databases.sh
scripts\28-postgresql\list-postgresql-databases.bat
```

## list-required-charts

List Helm repositories and version arguments used by the installer.

`@charts`

```
scripts/47-airgap/list-required-charts.sh
scripts\47-airgap\list-required-charts.bat
```

## list-required-images

List images referenced in local app builds and local charts. Resolve upstream charts separately.

`@images`

```
scripts/47-airgap/list-required-images.sh
scripts\47-airgap\list-required-images.bat
```

## list-scripts

List scripts.

`@index`

```
scripts/46-demos/list-scripts.sh
scripts\46-demos\list-scripts.bat
```

## load-docker-image

Load docker image.

`docker load -i {file}`

```
scripts/17-docker/load-docker-image.sh --file resource.yaml --dry-run
scripts\17-docker\load-docker-image.bat --file resource.yaml --dry-run
```

## load-image-archive-into-kind

Load image archive into kind.

`kind load image-archive {file} --name {cluster}`

```
scripts/18-kind/load-image-archive-into-kind.sh --cluster demo --file resource.yaml --dry-run
scripts\18-kind\load-image-archive-into-kind.bat --cluster demo --file resource.yaml --dry-run
```

## load-image-into-kind

Load image into kind.

`kind load docker-image {image}:{tag} --name {cluster}`

```
scripts/18-kind/load-image-into-kind.sh --cluster demo --image nginx --tag 1.27.5 --dry-run
scripts\18-kind\load-image-into-kind.bat --cluster demo --image nginx --tag 1.27.5 --dry-run
```

## load-java-image-kind

Load java image kind.

`kind load docker-image {image}:{tag} --name {cluster}`

```
scripts/29-java-build/load-java-image-kind.sh --cluster demo --image nginx --tag 1.27.5 --dry-run
scripts\29-java-build\load-java-image-kind.bat --cluster demo --image nginx --tag 1.27.5 --dry-run
```

## login-acr

Login acr.

`az acr login -n {registry}`

```
scripts/19-azure-aks/login-acr.sh --registry example --dry-run
scripts\19-azure-aks\login-acr.bat --registry example --dry-run
```

## logout-keycloak-user

Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.

`@kc logout {name}`

```
scripts/25-keycloak-realms/logout-keycloak-user.sh --name sample --dry-run
scripts\25-keycloak-realms\logout-keycloak-user.bat --name sample --dry-run
```

## mirror-container-images

Mirror container images.

`docker image push {registry}/{image}:{tag}`

```
scripts/47-airgap/mirror-container-images.sh --image nginx --registry example --tag 1.27.5 --dry-run
scripts\47-airgap\mirror-container-images.bat --image nginx --registry example --tag 1.27.5 --dry-run
```

## mirror-helm-charts

Mirror helm charts.

`helm push {file} oci://{registry}`

```
scripts/47-airgap/mirror-helm-charts.sh --file resource.yaml --registry example --dry-run
scripts\47-airgap\mirror-helm-charts.bat --file resource.yaml --registry example --dry-run
```

## package-helm-chart

Package helm chart.

`helm package {chart}`

```
scripts/16-helm/package-helm-chart.sh --chart ./helm/java-application --dry-run
scripts\16-helm\package-helm-chart.bat --chart ./helm/java-application --dry-run
```

## package-java-project

Package java project.

`mvn -f {root}/applications/{name}/pom.xml package`

```
scripts/29-java-build/package-java-project.sh --name sample --dry-run
scripts\29-java-build\package-java-project.bat --name sample --dry-run
```

## pause-deployment

Pause deployment.

`k rollout pause deployment/{deployment}`

```
scripts/06-deployments/pause-deployment.sh --context kind-demo --deployment java-api-server --dry-run
scripts\06-deployments\pause-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## pause-scaled-object

Pause scaled object.

`k annotate scaledobject {name} autoscaling.keda.sh/paused=true --overwrite`

```
scripts/32-keda/pause-scaled-object.sh --context kind-demo --name sample --dry-run
scripts\32-keda\pause-scaled-object.bat --context kind-demo --name sample --dry-run
```

## port-forward-cert-manager

Port forward cert manager.

`k port-forward svc/cert-manager {port}:{target-port}`

```
scripts/38-certificates/port-forward-cert-manager.sh --port 8080 --target-port 8080
scripts\38-certificates\port-forward-cert-manager.bat --port 8080 --target-port 8080
```

## port-forward-grafana

Port forward grafana.

`k port-forward svc/grafana {port}:{target-port}`

```
scripts/35-grafana/port-forward-grafana.sh --port 8080 --target-port 8080
scripts\35-grafana\port-forward-grafana.bat --port 8080 --target-port 8080
```

## port-forward-keda

Port forward keda.

`k port-forward svc/keda-operator {port}:{target-port}`

```
scripts/32-keda/port-forward-keda.sh --port 8080 --target-port 8080
scripts\32-keda\port-forward-keda.bat --port 8080 --target-port 8080
```

## port-forward-keycloak

Port forward keycloak.

`k port-forward svc/keycloak {port}:{target-port}`

```
scripts/24-keycloak/port-forward-keycloak.sh --port 8080 --target-port 8080
scripts\24-keycloak\port-forward-keycloak.bat --port 8080 --target-port 8080
```

## port-forward-kiali

Port forward kiali.

`k port-forward svc/kiali {port}:{target-port}`

```
scripts/36-kiali/port-forward-kiali.sh --port 8080 --target-port 8080
scripts\36-kiali\port-forward-kiali.bat --port 8080 --target-port 8080
```

## port-forward-pod

Port forward pod.

`k port-forward pod/{pod} {port}:{target-port}`

```
scripts/07-pods/port-forward-pod.sh --pod api-123 --port 8080 --target-port 8080
scripts\07-pods\port-forward-pod.bat --pod api-123 --port 8080 --target-port 8080
```

## port-forward-postgresql

Port forward postgresql.

`k port-forward svc/postgresql {port}:5432`

```
scripts/28-postgresql/port-forward-postgresql.sh --port 8080
scripts\28-postgresql\port-forward-postgresql.bat --port 8080
```

## port-forward-prometheus

Port forward prometheus.

`k port-forward svc/prometheus-operated {port}:9090`

```
scripts/34-prometheus/port-forward-prometheus.sh --port 8080
scripts\34-prometheus\port-forward-prometheus.bat --port 8080
```

## port-forward-service

Port forward service.

`k port-forward svc/{service} {port}:{target-port}`

```
scripts/10-services/port-forward-service.sh --port 8080 --service java-api-server --target-port 8080
scripts\10-services\port-forward-service.bat --port 8080 --service java-api-server --target-port 8080
```

## pull-docker-image

Pull docker image.

`docker pull {image}:{tag}`

```
scripts/17-docker/pull-docker-image.sh --image nginx --tag 1.27.5 --dry-run
scripts\17-docker\pull-docker-image.bat --image nginx --tag 1.27.5 --dry-run
```

## push-acr-image

Push acr image.

`docker push {registry}.azurecr.io/{image}:{tag}`

```
scripts/19-azure-aks/push-acr-image.sh --image nginx --registry example --tag 1.27.5 --dry-run
scripts\19-azure-aks\push-acr-image.bat --image nginx --registry example --tag 1.27.5 --dry-run
```

## push-docker-image

Push docker image.

`docker push {image}:{tag}`

```
scripts/17-docker/push-docker-image.sh --image nginx --tag 1.27.5 --dry-run
scripts\17-docker\push-docker-image.bat --image nginx --tag 1.27.5 --dry-run
```

## push-java-docker-image

Push java docker image.

`docker push {image}:{tag}`

```
scripts/29-java-build/push-java-docker-image.sh --image nginx --tag 1.27.5 --dry-run
scripts\29-java-build\push-java-docker-image.bat --image nginx --tag 1.27.5 --dry-run
```

## query-prometheus

Query prometheus.

`curl -fsSG {prometheus}/api/v1/query --data-urlencode query={query}`

```
scripts/34-prometheus/query-prometheus.sh --prometheus http://127.0.0.1:9090 --query up
scripts\34-prometheus\query-prometheus.bat --prometheus http://127.0.0.1:9090 --query up
```

## query-prometheus-range

Query prometheus range.

`curl -fsSG {prometheus}/api/v1/query_range --data-urlencode query={query} --data-urlencode start={start} --data-urlencode end={end} --data-urlencode step={step}`

```
scripts/34-prometheus/query-prometheus-range.sh --end example --prometheus http://127.0.0.1:9090 --query up --start example --step 30s
scripts\34-prometheus\query-prometheus-range.bat --end example --prometheus http://127.0.0.1:9090 --query up --start example --step 30s
```

## remove-helm-repository

Remove helm repository.

`helm repo remove {name}`

```
scripts/16-helm/remove-helm-repository.sh --name sample --dry-run
scripts\16-helm\remove-helm-repository.bat --name sample --dry-run
```

## remove-namespace-label

Remove namespace label.

`k label namespace {namespace} {key}-`

```
scripts/04-namespaces/remove-namespace-label.sh --context kind-demo --key example --namespace demo --dry-run
scripts\04-namespaces\remove-namespace-label.bat --context kind-demo --key example --namespace demo --dry-run
```

## remove-node-label

Remove node label.

`k label node {node} {key}-`

```
scripts/05-nodes/remove-node-label.sh --context kind-demo --key example --node demo-worker --dry-run
scripts\05-nodes\remove-node-label.bat --context kind-demo --key example --node demo-worker --dry-run
```

## remove-node-taint

Remove node taint.

`k taint nodes {node} {key}-`

```
scripts/05-nodes/remove-node-taint.sh --context kind-demo --key example --node demo-worker --dry-run
scripts\05-nodes\remove-node-taint.bat --context kind-demo --key example --node demo-worker --dry-run
```

## restart-deployment

Restart deployment.

`k rollout restart deployment/{deployment}`

```
scripts/06-deployments/restart-deployment.sh --context kind-demo --deployment java-api-server --dry-run
scripts\06-deployments\restart-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## restart-keycloak

Restart keycloak.

`k rollout restart deploy/keycloak`

```
scripts/24-keycloak/restart-keycloak.sh --context kind-demo --dry-run
scripts\24-keycloak\restart-keycloak.bat --context kind-demo --dry-run
```

## restore-configmap

Restore configmap.

`@restore configmap {file}`

```
scripts/40-restore/restore-configmap.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-configmap.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-deployment

Restore deployment.

`@restore deployment {file}`

```
scripts/40-restore/restore-deployment.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-deployment.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-destinationrule

Restore destinationrule.

`@restore destinationrule {file}`

```
scripts/40-restore/restore-destinationrule.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-destinationrule.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-networkpolicy

Restore networkpolicy.

`@restore networkpolicy {file}`

```
scripts/40-restore/restore-networkpolicy.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-networkpolicy.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-postgresql

Import into an empty lab database after hash verification. Stop Keycloak first.

`@db {context} {file}`

```
scripts/40-restore/restore-postgresql.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-postgresql.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-role

Restore role.

`@restore role {file}`

```
scripts/40-restore/restore-role.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-role.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-rolebinding

Restore rolebinding.

`@restore rolebinding {file}`

```
scripts/40-restore/restore-rolebinding.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-rolebinding.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-scaledobject

Restore scaledobject.

`@restore scaledobject {file}`

```
scripts/40-restore/restore-scaledobject.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-scaledobject.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-service

Restore service.

`@restore service {file}`

```
scripts/40-restore/restore-service.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-service.bat --context kind-demo --file resource.yaml --dry-run
```

## restore-virtualservice

Restore virtualservice.

`@restore virtualservice {file}`

```
scripts/40-restore/restore-virtualservice.sh --context kind-demo --file resource.yaml --dry-run
scripts\40-restore\restore-virtualservice.bat --context kind-demo --file resource.yaml --dry-run
```

## resume-cronjob

Resume cronjob.

`k patch cronjob {name} --type=merge -p {"spec":{"suspend":false}}`

```
scripts/06-deployments/resume-cronjob.sh --context kind-demo --name sample --dry-run
scripts\06-deployments\resume-cronjob.bat --context kind-demo --name sample --dry-run
```

## resume-deployment

Resume deployment.

`k rollout resume deployment/{deployment}`

```
scripts/06-deployments/resume-deployment.sh --context kind-demo --deployment java-api-server --dry-run
scripts\06-deployments\resume-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## resume-scaled-object

Resume scaled object.

`k annotate scaledobject {name} autoscaling.keda.sh/paused- --overwrite`

```
scripts/32-keda/resume-scaled-object.sh --context kind-demo --name sample --dry-run
scripts\32-keda\resume-scaled-object.bat --context kind-demo --name sample --dry-run
```

## rollback-deployment

Rollback deployment.

`k rollout undo deployment/{deployment}`

```
scripts/06-deployments/rollback-deployment.sh --context kind-demo --deployment java-api-server --dry-run
scripts\06-deployments\rollback-deployment.bat --context kind-demo --deployment java-api-server --dry-run
```

## rollback-helm-release

Rollback helm release.

`h rollback {release} {revision}`

```
scripts/16-helm/rollback-helm-release.sh --context kind-demo --release example --revision 1 --dry-run
scripts\16-helm\rollback-helm-release.bat --context kind-demo --release example --revision 1 --dry-run
```

## run-complete-demo

Install a fresh, dedicated Kind lab. Requires Docker, Kind, kubectl, Helm, OpenSSL, keytool and Python.

`@demo`

```
scripts/46-demos/run-complete-demo.sh --context kind-demo --dry-run
scripts\46-demos\run-complete-demo.bat --context kind-demo --dry-run
```

## run-cronjob

Run cronjob.

`k create job {name} --from=cronjob/{cronjob}`

```
scripts/06-deployments/run-cronjob.sh --context kind-demo --cronjob example --name sample --dry-run
scripts\06-deployments\run-cronjob.bat --context kind-demo --cronjob example --name sample --dry-run
```

## run-java-application

Run java application.

`java -jar {root}/applications/{name}/target/app.jar`

```
scripts/29-java-build/run-java-application.sh --name sample --dry-run
scripts\29-java-build\run-java-application.bat --name sample --dry-run
```

## run-java-tests

Run Maven verification in every Java project.

`@build`

```
scripts/42-testing/run-java-tests.sh --dry-run
scripts\42-testing\run-java-tests.bat --dry-run
```

## run-sso-tests

Run the Playwright sign-in smoke test with the demo admin.

`@python tests/browser.py`

```
scripts/42-testing/run-sso-tests.sh --dry-run
scripts\42-testing\run-sso-tests.bat --dry-run
```

## run-unit-tests

Run unit tests.

`@python tests/test_cli.py`

```
scripts/42-testing/run-unit-tests.sh
scripts\42-testing\run-unit-tests.bat
```

## save-docker-image

Save docker image.

`docker save -o {file} {image}:{tag}`

```
scripts/17-docker/save-docker-image.sh --file resource.yaml --image nginx --tag 1.27.5 --dry-run
scripts\17-docker\save-docker-image.bat --file resource.yaml --image nginx --tag 1.27.5 --dry-run
```

## scale-deployment

Scale deployment.

`k scale deployment/{deployment} --replicas={replicas}`

```
scripts/06-deployments/scale-deployment.sh --context kind-demo --deployment java-api-server --replicas 1 --dry-run
scripts\06-deployments\scale-deployment.bat --context kind-demo --deployment java-api-server --replicas 1 --dry-run
```

## scale-keycloak

Scale keycloak.

`k scale deploy/keycloak --replicas={replicas}`

```
scripts/24-keycloak/scale-keycloak.sh --context kind-demo --replicas 1 --dry-run
scripts\24-keycloak\scale-keycloak.bat --context kind-demo --replicas 1 --dry-run
```

## search-helm-chart

Search helm chart.

`helm search repo {chart}`

```
scripts/16-helm/search-helm-chart.sh --chart ./helm/java-application
scripts\16-helm\search-helm-chart.bat --chart ./helm/java-application
```

## search-logs

Search logs.

`k logs {pod}`

```
scripts/08-logs/search-logs.sh --pod api-123
scripts\08-logs\search-logs.bat --pod api-123
```

## search-scripts

Search scripts.

`@index {query}`

```
scripts/46-demos/search-scripts.sh --query up
scripts\46-demos\search-scripts.bat --query up
```

## set-azure-subscription

Set azure subscription.

`az account set --subscription {subscription}`

```
scripts/19-azure-aks/set-azure-subscription.sh --subscription example --dry-run
scripts\19-azure-aks\set-azure-subscription.bat --subscription example --dry-run
```

## suspend-cronjob

Suspend cronjob.

`k patch cronjob {name} --type=merge -p {"spec":{"suspend":true}}`

```
scripts/06-deployments/suspend-cronjob.sh --context kind-demo --name sample --dry-run
scripts\06-deployments\suspend-cronjob.bat --context kind-demo --name sample --dry-run
```

## switch-context

Switch context.

`kubectl config use-context {context}`

```
scripts/03-contexts/switch-context.sh --context kind-demo --dry-run
scripts\03-contexts\switch-context.bat --context kind-demo --dry-run
```

## switch-namespace

Switch namespace.

`k config set-context {context} --namespace {namespace}`

```
scripts/04-namespaces/switch-namespace.sh --context kind-demo --namespace demo --dry-run
scripts\04-namespaces\switch-namespace.bat --context kind-demo --namespace demo --dry-run
```

## tag-docker-image

Tag docker image.

`docker tag {image}:{tag} {registry}/{image}:{tag}`

```
scripts/17-docker/tag-docker-image.sh --image nginx --registry example --tag 1.27.5 --dry-run
scripts\17-docker\tag-docker-image.bat --image nginx --registry example --tag 1.27.5 --dry-run
```

## taint-node

Taint node.

`k taint nodes {node} {taint}`

```
scripts/05-nodes/taint-node.sh --context kind-demo --node demo-worker --taint example --dry-run
scripts\05-nodes\taint-node.bat --context kind-demo --node demo-worker --taint example --dry-run
```

## template-helm-chart

Template helm chart.

`helm template {release} {chart} -f {values}`

```
scripts/16-helm/template-helm-chart.sh --chart ./helm/java-application --release example --values values.yaml
scripts\16-helm\template-helm-chart.bat --chart ./helm/java-application --release example --values values.yaml
```

## test-api-authentication

Test api authentication.

`curl -sS --cacert {ca} -o {null} -w %{http_code} https://api.demo.local:8443/api/products`

```
scripts/31-sso/test-api-authentication.sh --ca example
scripts\31-sso\test-api-authentication.bat --ca example
```

## test-helm-release

Test helm release.

`h test {release}`

```
scripts/16-helm/test-helm-release.sh --context kind-demo --release example --dry-run
scripts\16-helm\test-helm-release.bat --context kind-demo --release example --dry-run
```

## test-java-project

Test java project.

`mvn -f {root}/applications/{name}/pom.xml test`

```
scripts/29-java-build/test-java-project.sh --name sample --dry-run
scripts\29-java-build\test-java-project.bat --name sample --dry-run
```

## test-mtls-rejection

Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.

`@mesh`

```
scripts/23-mtls/test-mtls-rejection.sh
scripts\23-mtls\test-mtls-rejection.bat
```

## test-mtls-success

Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.

`@mesh`

```
scripts/23-mtls/test-mtls-success.sh
scripts\23-mtls\test-mtls-success.bat
```

## test-protected-page

Test protected page.

`curl -sS --cacert {ca} -o {null} -w %{http_code} https://app.demo.local:8443/`

```
scripts/31-sso/test-protected-page.sh --ca example
scripts\31-sso\test-protected-page.bat --ca example
```

## test-public-home

Test public home.

`curl -sS --cacert {ca} -o {null} -w %{http_code} https://home.demo.local:8443/`

```
scripts/31-sso/test-public-home.sh --ca example
scripts\31-sso\test-public-home.bat --ca example
```

## uncordon-node

Uncordon node.

`k uncordon {node}`

```
scripts/05-nodes/uncordon-node.sh --context kind-demo --node demo-worker --dry-run
scripts\05-nodes\uncordon-node.bat --context kind-demo --node demo-worker --dry-run
```

## uninstall-cert-manager

Uninstall cert manager.

`h uninstall cert-manager`

```
scripts/38-certificates/uninstall-cert-manager.sh --context kind-demo --dry-run
scripts\38-certificates\uninstall-cert-manager.bat --context kind-demo --dry-run
```

## uninstall-grafana

Uninstall grafana.

`h uninstall grafana`

```
scripts/35-grafana/uninstall-grafana.sh --context kind-demo --dry-run
scripts\35-grafana\uninstall-grafana.bat --context kind-demo --dry-run
```

## uninstall-helm-release

Uninstall helm release.

`h uninstall {release}`

```
scripts/16-helm/uninstall-helm-release.sh --context kind-demo --release example --dry-run
scripts\16-helm\uninstall-helm-release.bat --context kind-demo --release example --dry-run
```

## uninstall-istio-base

Uninstall istio base.

`h uninstall istio-base`

```
scripts/20-istio/uninstall-istio-base.sh --context kind-demo --dry-run
scripts\20-istio\uninstall-istio-base.bat --context kind-demo --dry-run
```

## uninstall-istio-gateway

Uninstall istio gateway.

`h uninstall istio-ingress`

```
scripts/20-istio/uninstall-istio-gateway.sh --context kind-demo --dry-run
scripts\20-istio\uninstall-istio-gateway.bat --context kind-demo --dry-run
```

## uninstall-istio-routing

Uninstall istio routing.

`h uninstall istio-routing`

```
scripts/21-istio-routing/uninstall-istio-routing.sh --context kind-demo --dry-run
scripts\21-istio-routing\uninstall-istio-routing.bat --context kind-demo --dry-run
```

## uninstall-istio-security

Uninstall istio security.

`h uninstall istio-security`

```
scripts/22-istio-security/uninstall-istio-security.sh --context kind-demo --dry-run
scripts\22-istio-security\uninstall-istio-security.bat --context kind-demo --dry-run
```

## uninstall-istiod

Uninstall istiod.

`h uninstall istiod`

```
scripts/20-istio/uninstall-istiod.sh --context kind-demo --dry-run
scripts\20-istio\uninstall-istiod.bat --context kind-demo --dry-run
```

## uninstall-keda

Uninstall keda.

`h uninstall keda`

```
scripts/32-keda/uninstall-keda.sh --context kind-demo --dry-run
scripts\32-keda\uninstall-keda.bat --context kind-demo --dry-run
```

## uninstall-keda-scaling

Uninstall keda scaling.

`h uninstall keda-scaling`

```
scripts/32-keda/uninstall-keda-scaling.sh --context kind-demo --dry-run
scripts\32-keda\uninstall-keda-scaling.bat --context kind-demo --dry-run
```

## uninstall-keycloak

Uninstall keycloak.

`h uninstall keycloak`

```
scripts/24-keycloak/uninstall-keycloak.sh --context kind-demo --dry-run
scripts\24-keycloak\uninstall-keycloak.bat --context kind-demo --dry-run
```

## uninstall-keycloak-realm

Uninstall keycloak realm.

`h uninstall keycloak-realm`

```
scripts/25-keycloak-realms/uninstall-keycloak-realm.sh --context kind-demo --dry-run
scripts\25-keycloak-realms\uninstall-keycloak-realm.bat --context kind-demo --dry-run
```

## uninstall-kiali

Uninstall kiali.

`h uninstall kiali`

```
scripts/36-kiali/uninstall-kiali.sh --context kind-demo --dry-run
scripts\36-kiali\uninstall-kiali.bat --context kind-demo --dry-run
```

## uninstall-metrics-server

Uninstall metrics server.

`h uninstall metrics-server`

```
scripts/48-optional-components/uninstall-metrics-server.sh --context kind-demo --dry-run
scripts\48-optional-components\uninstall-metrics-server.bat --context kind-demo --dry-run
```

## uninstall-oauth2-proxy

Uninstall oauth2 proxy.

`h uninstall oauth2-proxy`

```
scripts/31-sso/uninstall-oauth2-proxy.sh --context kind-demo --dry-run
scripts\31-sso\uninstall-oauth2-proxy.bat --context kind-demo --dry-run
```

## uninstall-opentelemetry

Uninstall opentelemetry.

`h uninstall opentelemetry`

```
scripts/37-tracing/uninstall-opentelemetry.sh --context kind-demo --dry-run
scripts\37-tracing\uninstall-opentelemetry.bat --context kind-demo --dry-run
```

## uninstall-postgresql

Uninstall postgresql.

`h uninstall postgresql`

```
scripts/28-postgresql/uninstall-postgresql.sh --context kind-demo --dry-run
scripts\28-postgresql\uninstall-postgresql.bat --context kind-demo --dry-run
```

## uninstall-prometheus

Uninstall prometheus.

`h uninstall prometheus`

```
scripts/34-prometheus/uninstall-prometheus.sh --context kind-demo --dry-run
scripts\34-prometheus\uninstall-prometheus.bat --context kind-demo --dry-run
```

## uninstall-queue-lab

Remove the broker and discard pending test messages.

`h uninstall queue-lab`

```
scripts/32-keda/uninstall-queue-lab.sh --context kind-demo --dry-run
scripts\32-keda\uninstall-queue-lab.bat --context kind-demo --dry-run
```

## update-deployment-image

Update deployment image.

`k set image deployment/{deployment} {container}={image}:{tag}`

```
scripts/06-deployments/update-deployment-image.sh --context kind-demo --container example --deployment java-api-server --image nginx --tag 1.27.5 --dry-run
scripts\06-deployments\update-deployment-image.bat --context kind-demo --container example --deployment java-api-server --image nginx --tag 1.27.5 --dry-run
```

## update-helm-repositories

Update helm repositories.

`helm repo update`

```
scripts/16-helm/update-helm-repositories.sh --dry-run
scripts\16-helm\update-helm-repositories.bat --dry-run
```

## upgrade-cert-manager

Manage cert-manager using Helm. Inspect existing releases and managed add-ons first.

`h upgrade cert-manager cert-manager --repo https://charts.jetstack.io --version v1.22.0 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set crds.enabled=true`

```
scripts/38-certificates/upgrade-cert-manager.sh --context kind-demo --timeout 300 --dry-run
scripts\38-certificates\upgrade-cert-manager.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-grafana

Manage grafana using Helm. Inspect existing releases and managed add-ons first.

`h upgrade grafana grafana --repo https://grafana.github.io/helm-charts --version 10.5.15 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/35-grafana/upgrade-grafana.sh --context kind-demo --timeout 300 --dry-run
scripts\35-grafana\upgrade-grafana.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-helm-chart

Upgrade helm chart.

`h upgrade {release} {chart} --version {chart-version} -f {values} --wait`

```
scripts/16-helm/upgrade-helm-chart.sh --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
scripts\16-helm\upgrade-helm-chart.bat --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
```

## upgrade-istio-base

Manage istio-base using Helm. Inspect existing releases and managed add-ons first.

`h upgrade istio-base base --repo https://istio-release.storage.googleapis.com/charts --version 1.29.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/20-istio/upgrade-istio-base.sh --context kind-demo --timeout 300 --dry-run
scripts\20-istio\upgrade-istio-base.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-istio-gateway

Manage istio-gateway using Helm. Inspect existing releases and managed add-ons first.

`h upgrade istio-ingress gateway --repo https://istio-release.storage.googleapis.com/charts --version 1.29.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set service.type=ClusterIP`

```
scripts/20-istio/upgrade-istio-gateway.sh --context kind-demo --timeout 300 --dry-run
scripts\20-istio\upgrade-istio-gateway.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-istio-routing

Manage istio-routing using Helm. Inspect existing releases and managed add-ons first.

`h upgrade istio-routing {root}/helm/istio-routing --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/21-istio-routing/upgrade-istio-routing.sh --context kind-demo --timeout 300 --dry-run
scripts\21-istio-routing\upgrade-istio-routing.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-istio-security

Manage istio-security using Helm. Inspect existing releases and managed add-ons first.

`h upgrade istio-security {root}/helm/istio-security --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/22-istio-security/upgrade-istio-security.sh --context kind-demo --timeout 300 --dry-run
scripts\22-istio-security\upgrade-istio-security.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-istiod

Manage istiod using Helm. Inspect existing releases and managed add-ons first.

`h upgrade istiod istiod --repo https://istio-release.storage.googleapis.com/charts --version 1.29.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/20-istio/upgrade-istiod.sh --context kind-demo --timeout 300 --dry-run
scripts\20-istio\upgrade-istiod.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-keda

Manage keda using Helm. Inspect existing releases and managed add-ons first.

`h upgrade keda keda --repo https://kedacore.github.io/charts --version 2.21.2 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/32-keda/upgrade-keda.sh --context kind-demo --timeout 300 --dry-run
scripts\32-keda\upgrade-keda.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-keda-scaling

Manage keda-scaling using Helm. Inspect existing releases and managed add-ons first.

`h upgrade keda-scaling {root}/helm/keda-scaling --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/32-keda/upgrade-keda-scaling.sh --context kind-demo --timeout 300 --dry-run
scripts\32-keda\upgrade-keda-scaling.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-keycloak

Manage keycloak using Helm. Inspect existing releases and managed add-ons first.

`h upgrade keycloak {root}/helm/keycloak --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/24-keycloak/upgrade-keycloak.sh --context kind-demo --timeout 300 --dry-run
scripts\24-keycloak\upgrade-keycloak.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-keycloak-realm

Manage keycloak-realm using Helm. Inspect existing releases and managed add-ons first.

`h upgrade keycloak-realm {root}/helm/keycloak-realm --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/25-keycloak-realms/upgrade-keycloak-realm.sh --context kind-demo --timeout 300 --dry-run
scripts\25-keycloak-realms\upgrade-keycloak-realm.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-kiali

Manage kiali using Helm. Inspect existing releases and managed add-ons first.

`h upgrade kiali kiali-server --repo https://kiali.org/helm-charts --version 2.36.1 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set external_services.prometheus.url=http://prometheus-operated.monitoring.svc:9090`

```
scripts/36-kiali/upgrade-kiali.sh --context kind-demo --timeout 300 --dry-run
scripts\36-kiali\upgrade-kiali.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-metrics-server

Manage metrics-server using Helm. Inspect existing releases and managed add-ons first.

`h upgrade metrics-server metrics-server --repo https://kubernetes-sigs.github.io/metrics-server --version 3.14.0 --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/48-optional-components/upgrade-metrics-server.sh --context kind-demo --timeout 300 --dry-run
scripts\48-optional-components\upgrade-metrics-server.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-oauth2-proxy

Manage oauth2-proxy using Helm. Inspect existing releases and managed add-ons first.

`h upgrade oauth2-proxy oauth2-proxy --repo https://oauth2-proxy.github.io/manifests --version 10.7.4 --create-namespace --wait --wait-for-jobs --timeout {timeout}s -f {values}`

```
scripts/31-sso/upgrade-oauth2-proxy.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
scripts\31-sso\upgrade-oauth2-proxy.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```

## upgrade-opentelemetry

Manage opentelemetry using Helm. Inspect existing releases and managed add-ons first.

`h upgrade opentelemetry opentelemetry-collector --repo https://open-telemetry.github.io/opentelemetry-helm-charts --version 0.185.0 --create-namespace --wait --wait-for-jobs --timeout {timeout}s -f {values}`

```
scripts/37-tracing/upgrade-opentelemetry.sh --context kind-demo --timeout 300 --values values.yaml --dry-run
scripts\37-tracing\upgrade-opentelemetry.bat --context kind-demo --timeout 300 --values values.yaml --dry-run
```

## upgrade-postgresql

Manage postgresql using Helm. Inspect existing releases and managed add-ons first.

`h upgrade postgresql {root}/helm/postgresql --create-namespace --wait --wait-for-jobs --timeout {timeout}s`

```
scripts/28-postgresql/upgrade-postgresql.sh --context kind-demo --timeout 300 --dry-run
scripts\28-postgresql\upgrade-postgresql.bat --context kind-demo --timeout 300 --dry-run
```

## upgrade-prometheus

Manage prometheus using Helm. Inspect existing releases and managed add-ons first.

`h upgrade prometheus kube-prometheus-stack --repo https://prometheus-community.github.io/helm-charts --version 96.11.1 --create-namespace --wait --wait-for-jobs --timeout {timeout}s --set grafana.enabled=false`

```
scripts/34-prometheus/upgrade-prometheus.sh --context kind-demo --timeout 300 --dry-run
scripts\34-prometheus\upgrade-prometheus.bat --context kind-demo --timeout 300 --dry-run
```

## validate-certificate-chain

Validate certificate chain.

`openssl verify -CAfile {ca} {cert}`

```
scripts/23-mtls/validate-certificate-chain.sh --ca example --cert example
scripts\23-mtls\validate-certificate-chain.bat --ca example --cert example
```

## validate-script-parity

Validate script parity.

`@python tests/parity.py`

```
scripts/42-testing/validate-script-parity.sh
scripts\42-testing\validate-script-parity.bat
```

## verify-certificate-expiration

Verify certificate expiration.

`openssl x509 -in {cert} -noout -checkend 86400`

```
scripts/23-mtls/verify-certificate-expiration.sh --cert example
scripts\23-mtls\verify-certificate-expiration.bat --cert example
```

## verify-certificate-san

Verify certificate san.

`openssl x509 -in {cert} -noout -ext subjectAltName`

```
scripts/23-mtls/verify-certificate-san.sh --cert example
scripts\23-mtls\verify-certificate-san.bat --cert example
```

## verify-complete-demo

Verify complete demo.

`@report nodes pods deployments services events peerauthentications scaledobjects`

```
scripts/46-demos/verify-complete-demo.sh
scripts\46-demos\verify-complete-demo.bat
```

## verify-istio-base

Verify istio base.

`k get crd gateways.networking.istio.io`

```
scripts/20-istio/verify-istio-base.sh
scripts\20-istio\verify-istio-base.bat
```

## verify-istio-gateway

Verify istio gateway.

`k rollout status deploy/istio-ingress -n istio-ingress`

```
scripts/20-istio/verify-istio-gateway.sh
scripts\20-istio\verify-istio-gateway.bat
```

## verify-istiod

Verify istiod.

`k rollout status deploy/istiod -n istio-system`

```
scripts/20-istio/verify-istiod.sh
scripts\20-istio\verify-istiod.bat
```

## verify-mtls

Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.

`@mesh`

```
scripts/23-mtls/verify-mtls.sh
scripts\23-mtls\verify-mtls.bat
```

## verify-sidecars

Verify sidecars.

`k get pods -o custom-columns=NAME:.metadata.name,CONTAINERS:.spec.containers[*].name`

```
scripts/20-istio/verify-sidecars.sh
scripts\20-istio\verify-sidecars.bat
```

## wait-for-deployment

Wait for deployment.

`k wait deployment/{deployment} --for=condition=Available --timeout={timeout}s`

```
scripts/06-deployments/wait-for-deployment.sh --deployment java-api-server --timeout 300
scripts\06-deployments\wait-for-deployment.bat --deployment java-api-server --timeout 300
```

## wait-for-pod

Wait for pod.

`k wait pod/{pod} --for=condition=Ready --timeout={timeout}s`

```
scripts/07-pods/wait-for-pod.sh --pod api-123 --timeout 300
scripts\07-pods\wait-for-pod.bat --pod api-123 --timeout 300
```

## watch-deployment

Watch deployment.

`k get deploy {deployment} -w`

```
scripts/06-deployments/watch-deployment.sh --deployment java-api-server
scripts\06-deployments\watch-deployment.bat --deployment java-api-server
```

## watch-hpa

Watch hpa.

`k get hpa -w`

```
scripts/33-autoscaling/watch-hpa.sh
scripts\33-autoscaling\watch-hpa.bat
```

## watch-keda-scaling

Watch keda scaling.

`k get scaledobjects -w`

```
scripts/32-keda/watch-keda-scaling.sh
scripts\32-keda\watch-keda-scaling.bat
```

## watch-nodes

Watch nodes.

`k get nodes -w`

```
scripts/05-nodes/watch-nodes.sh
scripts\05-nodes\watch-nodes.bat
```

## watch-pods

Watch pods.

`k get pods -w`

```
scripts/07-pods/watch-pods.sh
scripts\07-pods\watch-pods.bat
```

## watch-replica-count

Watch replica count.

`k get deploy {deployment} -w`

```
scripts/33-autoscaling/watch-replica-count.sh --deployment java-api-server
scripts\33-autoscaling\watch-replica-count.bat --deployment java-api-server
```
