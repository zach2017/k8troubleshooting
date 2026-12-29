# Troubleshooting Kubernetes from the terminal

**Field guide · Kind, Docker Desktop, AKS and existing Kubernetes clusters**

Start with the symptom, run one block at a time and keep the first error. Check the context before inspecting an environment. These checks do not deploy, restart or delete workloads. Port forwards open temporary local connections. The two exec examples run diagnostic commands inside existing pods.

| Symptom | Start here |
|---|---|
| Cannot connect, Unauthorized or Forbidden | [Access](#access) · [Kind and AKS](#platform) |
| Pending, restarting, missing images or memory errors | [Placement](#placement) · [Logs](#logs) |
| New version never becomes ready | [Rollouts](#rollouts) · [Spring](#spring) |
| Timeout, connection refused or 503 | [Service path](#service) · [Gateway](#gateway) |
| Login loop, 401 or 403 | [Identity](#identity) · [Mesh](#mesh) |
| Certificate required or unknown CA | [TLS](#tls) |
| Database or volume problem | [Storage](#storage) |
| Zero workers or scaling stuck | [KEDA](#keda) |
| Empty dashboard | [Metrics](#metrics) |

## 01 · Confirm access and scope {#access}

Run individual lines in Bash, PowerShell or Windows Command Prompt. Use **curl.exe** in Windows PowerShell. Replace uppercase names such as POD_NAME with the actual name from the preceding list. The lab namespaces are demo, identity, database, istio-system, istio-ingress, keda, scaling and monitoring. Optional components may be absent.

```sh
kubectl config get-contexts
kubectl config current-context
kubectl cluster-info
kubectl get --raw="/readyz?verbose"
kubectl get nodes -o wide
kubectl get namespaces
kubectl auth can-i list pods -n demo
kubectl auth can-i get pods --subresource=log -n demo
```

The remaining examples use the current context. If it is wrong, stop. Use an explicit target on each command, for example **kubectl --context kind-demo -n demo get pods**. Helm uses **--kube-context**. Do not switch a shared kubeconfig just to run a check.

- **No context or localhost:8080** usually points to missing or unreadable kubeconfig. Check the terminal account and KUBECONFIG.
- **Timeout** points first to DNS, VPN, endpoint access or a firewall. A timeout before connecting says little about the application.
- **Unauthorized** calls for a credential check. **Forbidden** indicates a permissions problem. Check the exact operation and namespace. A managed cluster can deny readiness or node inspection while allowing namespace access.

## 02 · Take a quick snapshot {#snapshot}

```sh
kubectl get deployments,statefulsets,daemonsets -A
kubectl get pods -A -o wide
kubectl get events -A --field-selector type=Warning --sort-by=.metadata.creationTimestamp
kubectl -n demo get deploy,rs,pods,svc -o wide
kubectl -n demo get events --sort-by=.metadata.creationTimestamp
```

If all namespaces are forbidden, use the last two lines. Compare READY with desired replicas and look for a common node, recent release or shared dependency. A Running pod can still be unready. Events can expire or repeat. Creation order does not show the last occurrence of a repeated event.

**Example** — If only the API is down, inspect its deployment and pods. If all pods on one node fail together, inspect that node before changing application settings.

## 03 · Pending pods, image pulls and memory {#placement}

```sh
kubectl -n demo get pods -l app=java-api-server -o wide
kubectl -n demo describe pod POD_NAME
kubectl -n demo get events --field-selector involvedObject.name=POD_NAME --sort-by=.metadata.creationTimestamp
kubectl describe node NODE_NAME
kubectl -n demo get resourcequota,limitrange,pvc
kubectl top nodes
kubectl -n demo top pod POD_NAME --containers
```

| Evidence | What to check next |
|---|---|
| FailedScheduling | Read the event message. Compare CPU and memory requests against allocatable resources and existing requests. Check taints, affinity and unbound claims. |
| ErrImagePull or ImagePullBackOff | Check the exact repository and tag in describe, then registry permissions, architecture and network access. See section 13. |
| CreateContainerConfigError | Compare the referenced Secret or ConfigMap name and key with the resources in this namespace. |
| OOMKilled | Inspect Last State and the memory limit. Current usage can be low after a restart. Exit 137 alone does not establish an OOM kill. |
| Metrics API unavailable | Check section 12. Scheduling still uses resource requests when live metrics are unavailable. |

## 04 · Find the failure before the restart {#logs}

```sh
kubectl -n demo get pod POD_NAME -o jsonpath="{.spec.containers[*].name}"
kubectl -n demo logs POD_NAME -c app --since=30m --tail=200 --timestamps
kubectl -n demo logs POD_NAME -c app --previous --tail=150 --timestamps
kubectl -n demo logs -l app=java-api-server -c app --prefix --since=15m --tail=100
kubectl -n demo logs POD_NAME -c app --follow --tail=30
```

**CrashLoopBackOff** means Kubernetes is delaying repeated starts. Start with previous logs and the pod's Last State. In Spring look for the first failed dependency and the deepest relevant “Caused by” line. If there is no previous container, use current logs and events. A replacement pod has a different history.

For an init container use its actual name in place of app. For a sidecar use istio-proxy. Stop a live stream with Ctrl+C. Avoid sharing raw logs, authentication headers, cookies and tokens.

## 05 · Stalled rollout or failed Helm install {#rollouts}

```sh
kubectl -n demo rollout status deployment/java-api-server --timeout=30s
kubectl -n demo rollout history deployment/java-api-server
kubectl -n demo describe deployment java-api-server
kubectl -n demo get replicasets -l app=java-api-server
helm list -A --all
helm status java-api-server -n demo
helm history java-api-server -n demo
kubectl -n identity get jobs,pods
```

A 30-second timeout means the rollout did not finish during the observation window. Compare the newest ReplicaSet with its pods and look for admission failures, quota errors or failed probes. If Helm cannot find the release, check its namespace and actual name. A raw kubectl deployment may have no Helm release.

For a failed realm job, use its name from the list. The chart deletes successful hook jobs.

```sh
helm history keycloak-realm -n identity
kubectl -n identity describe job REALM_JOB
kubectl -n identity logs job/REALM_JOB --tail=100
```

## 06 · Is the Java app itself healthy? {#spring}

Keep this command running in terminal A. Use the selected API pod from section 3.

```sh
kubectl -n demo port-forward pod/POD_NAME 19090:9090
```

In terminal B, check both endpoints. The left side of 19090:9090 is your local port.

```sh
curl -i --max-time 8 http://127.0.0.1:19090/actuator/health/liveness
curl -i --max-time 8 http://127.0.0.1:19090/actuator/health/readiness
```

Expect HTTP 200 and UP for a healthy probe. Liveness asks whether the process can continue. Readiness asks whether it should receive traffic. A 404 suggests a path or port mismatch. Connection refused suggests startup or listener trouble. These checks bypass the normal Service and gateway path. Stop the tunnel with Ctrl+C.

## 07 · Follow the Service to a ready pod {#service}

A Service works like a store phone number. Its selector identifies the workstations that can answer. EndpointSlices show where Kubernetes can send the call.

```sh
kubectl -n demo describe service java-api-server
kubectl -n demo get pods -l app=java-api-server --show-labels
kubectl -n demo get endpointslices -l kubernetes.io/service-name=java-api-server -o yaml
kubectl -n demo get networkpolicies
kubectl -n kube-system get pods -l k8s-app=kube-dns
```

Compare the selector, pod labels, endpoint addresses, ready conditions and target ports. The API uses 8080. Management uses 9090. An empty slice suggests a selector or workload problem. A present but unready endpoint points back to the readiness check.

If the toolkit's optional test pods already exist, run the following from the same namespace. The first checks DNS. The second uses the public home backend because the API restricts caller identity.

```sh
kubectl -n demo get pods test-dns test-mesh
kubectl -n demo exec test-dns -c test-dns -- nslookup java-api-server.demo.svc
kubectl -n demo exec test-mesh -c test-mesh -- curl -i --max-time 8 http://java-home:8080/
```

A missing test pod or binary is a missing prerequisite. If DNS resolves but the request times out, inspect ingress and egress policies, target readiness and mesh membership. A local port forward cannot establish that in-cluster DNS works.

## 08 · Gateway errors and browser access {#gateway}

```sh
kubectl -n istio-ingress get deploy,svc,pods --show-labels
kubectl -n demo get gateways.networking.istio.io,virtualservices.networking.istio.io
kubectl -n demo describe gateway.networking.istio.io market
kubectl -n demo get virtualservice java-api-server -o yaml
istioctl analyze -n demo
```

Compare gateway selectors with the actual ingress pod labels. Verify the 443 listener, hostname and backend port. On AKS discover the managed gateway namespace first. Use these lab names only for the self-managed setup.

In terminal A, forward the gateway. Keep the default loopback binding.

```sh
kubectl -n istio-ingress port-forward service/istio-ingress 8443:443
```

In terminal B, run from the folder containing lab-tls. Each --resolve entry directs only this curl call to loopback while preserving the TLS hostname. These checks do not edit the hosts file.

```sh
curl -sS -i --max-time 10 --cacert lab-tls/ca.crt --resolve home.demo.local:8443:127.0.0.1 https://home.demo.local:8443/
curl -sS -D - -o /dev/null --cacert lab-tls/ca.crt --resolve app.demo.local:8443:127.0.0.1 https://app.demo.local:8443/
curl -sS -i --max-time 10 --cacert lab-tls/ca.crt --resolve api.demo.local:8443:127.0.0.1 https://api.demo.local:8443/api/products
```

On Windows replace **/dev/null** with **NUL**. Keep headers private. Check the first response before following redirects.

| Result | Meaning in this lab |
|---|---|
| Home 200 | Gateway and public route responded. |
| Protected site 302 | Inspect Location for the sign-in path. A login page can also return 200. |
| API 401 without a token | Expected Spring challenge. If the mesh requires a principal it can deny first with 403. |
| 404 | Compare Host, route bindings and application path. |
| 502 or 503 | Inspect ready endpoints, destination port, TLS protocol and proxy response flags. |
| 504 | Compare gateway timeout with application latency and dependency logs. |

## 09 · Keycloak, SSO and authorization {#identity}

Keep the gateway tunnel open for discovery. Never paste private tokens into online decoders.

```sh
kubectl -n identity get deploy,svc,pods
kubectl -n identity logs deployment/keycloak --since=15m --tail=100
kubectl -n demo logs deployment/java-web-client -c app --tail=80
kubectl -n demo logs deployment/java-api-server -c app --tail=80
kubectl -n identity get service keycloak -o jsonpath="{.spec.clusterIP}"
kubectl -n demo get deployment java-web-client -o jsonpath="{.spec.template.spec.hostAliases}"
curl -fsS --cacert lab-tls/ca.crt --resolve keycloak.demo.local:8443:127.0.0.1 https://keycloak.demo.local:8443/realms/demorealm/.well-known/openid-configuration
```

- **Login loop or invalid redirect** — Compare the browser origin, forwarded scheme and port. The web callback is https://app.demo.local:8443/login/oauth2/code/kc. The admin client uses admin.demo.local.
- **Issuer mismatch** — Discovery should report https://keycloak.demo.local:8443/realms/demorealm. In this lab the Java host alias must match the current Keycloak ClusterIP. A recreated Service can change that IP.
- **401** — Check expiry, issuer, signature and audience java-api-server. The API needs an access token.
- **403** — Compare user roles and the caller's service account. A viewer can list products but cannot delete. If there is no application log for the request, check Envoy first.
- **Missing client configuration** — Verify Secret names with kubectl -n demo get secrets. Do not export the values.

## 10 · Separate mesh identity from Java TLS {#mesh}

```sh
kubectl get namespace demo --show-labels
kubectl -n demo get pod POD_NAME -o jsonpath="{.spec.serviceAccountName} {.spec.containers[*].name}"
kubectl -n demo get peerauthentications,authorizationpolicies,requestauthentications,destinationrules
kubectl -n demo describe authorizationpolicy api
istioctl proxy-status
istioctl proxy-config listeners POD_NAME -n demo
istioctl proxy-config clusters POD_NAME -n demo
istioctl proxy-config endpoints POD_NAME -n demo
istioctl proxy-config secret POD_NAME -n demo
kubectl -n demo logs POD_NAME -c istio-proxy --since=10m --tail=80
```

For this sidecar lab, expect an istio-proxy container and synchronized configuration. Check the **client** proxy for outbound clusters and endpoints, then the **server** for inbound policies. STRICT requires mesh identity. The API allowlist also checks service accounts. The optional Envoy JWT rule appears only when public keys were configured. A synchronized proxy alone cannot prove encryption.

### Java certificate checks {#tls}

Use OpenSSL from the directory containing the generated files. On Windows this requires an OpenSSL installation.

```sh
openssl x509 -in lab-tls/server.crt -noout -subject -issuer -dates -ext subjectAltName
openssl verify -CAfile lab-tls/ca.crt -purpose sslserver lab-tls/server.crt
openssl verify -CAfile lab-tls/ca.crt -purpose sslclient lab-tls/client.crt
kubectl -n demo logs deployment/java-mtls-client -c app --tail=80
kubectl -n demo port-forward service/java-mtls-server 18443:8443
```

In another terminal, compare two requests. Use a curl build with PEM client-certificate support.

```sh
curl -i --cacert lab-tls/ca.crt https://127.0.0.1:18443/
curl -i --cacert lab-tls/ca.crt --cert lab-tls/client.crt --key lab-tls/client.key https://127.0.0.1:18443/
```

The first should fail because the client certificate is missing. The second should return the accepted client subject. If both fail, verify the CA, SAN, expiration and deployed trust store. Keep the private key local. Do not bypass verification. These tests isolate Java TLS. Use destination-side Istio telemetry for mesh transport.

## 11 · PostgreSQL and persistent storage {#storage}

```sh
kubectl get storageclasses
kubectl -n database get statefulset,pods,pvc,svc
kubectl -n database describe pvc CLAIM_NAME
kubectl -n database get events --field-selector type=Warning
kubectl -n database logs postgresql-0 --tail=100
kubectl -n database exec postgresql-0 -- pg_isready -U keycloak -d keycloak
```

Replace CLAIM_NAME with the actual PVC. Pending can be normal with WaitForFirstConsumer until a pod is scheduled. Check provisioner events, zone constraints and mount errors. “Accepting connections” establishes server availability only. For password errors check the Keycloak database configuration and credential rotation history. Avoid deleting a claim to fix authentication.

## 12 · KEDA and missing metrics {#keda}

```sh
kubectl -n keda get deploy,pods
kubectl -n scaling get scaledobjects,hpa,deploy,jobs
kubectl -n scaling describe scaledobject orders
kubectl -n scaling logs job/send-orders --tail=50
kubectl -n scaling get triggerauthentication orders
kubectl -n keda logs deployment/keda-operator --since=15m --tail=100
kubectl get apiservice v1beta1.external.metrics.k8s.io
kubectl -n scaling get deployment order-worker -w
```

The optional RabbitMQ lab uses orders, send-orders and order-worker. For the built-in cron lab inspect **market-worker** instead. The cron window requests two replicas for the first four minutes in each ten-minute UTC cycle. Zero can be correct outside that window. Check Ready, Active, polling interval, metric errors and cooldown before trying manual scaling. Stop watches with Ctrl+C.

### Empty dashboards {#metrics}

```sh
kubectl get apiservice v1beta1.metrics.k8s.io
kubectl -n monitoring get pods,svc
kubectl get servicemonitors -A
kubectl -n monitoring port-forward service/prometheus-operated 19091:9090
```

If the optional Prometheus stack exists, open http://127.0.0.1:19091/ and try these expressions separately.

```promql
up == 0
sum by (namespace,pod) (increase(kube_pod_container_status_restarts_total[15m]))
sum by (destination_service,connection_security_policy) (rate(istio_requests_total{reporter="destination"}[5m]))
```

Check **up** first to confirm targets exist. A missing series can mean the exporter or scrape target is absent. For mesh evidence generate traffic and find mutual_tls for the intended destination. Check whether an authorized scraper can reach management port 9090 under the lab's STRICT policy. Kubernetes resource metrics, KEDA external metrics and Prometheus are separate paths.

## 13 · Kind, Docker Desktop and Azure AKS {#platform}

### Local images

```sh
docker version
docker context show
docker image ls
kind get clusters
kind get nodes --name demo
kubectl -n demo get deployment java-api-server -o jsonpath="{.spec.template.spec.containers[*].image}"
```

Kind commands apply only to Kind. Compare image names and tags. A host image can exist without being available inside a Kind node. If the node name is demo-control-plane, inspect its image cache with **docker exec demo-control-plane crictl images**. For Docker Desktop check the Kubernetes context and whether its cluster is running.

### Existing AKS cluster

```sh
az account show --query "{subscription:name,id:id,tenant:tenantId}" -o table
az aks list -o table
az aks show -g RESOURCE_GROUP -n CLUSTER_NAME --query "{state:provisioningState,version:kubernetesVersion,private:apiServerAccessProfile.enablePrivateCluster,nodeRG:nodeResourceGroup}" -o yaml
az aks nodepool list -g RESOURCE_GROUP --cluster-name CLUSTER_NAME -o table
az aks show -g RESOURCE_GROUP -n CLUSTER_NAME --query "{mesh:serviceMeshProfile,keda:workloadAutoScalerProfile.keda}" -o yaml
az acr repository show-tags -n REGISTRY_NAME --repository java-api-server -o table
kubectl get deployments -A
```

Compare Azure subscription, cluster name and kubectl context before proceeding. A successful Azure query does not establish Kubernetes API connectivity. Private AKS may need corporate DNS and VPN. For image failures check the actual kubelet identity's registry access as well as tag existence. Detect managed Istio and KEDA before installing anything. Managed deployments can use different names and namespaces.

## 14 · Capture evidence and verify recovery {#evidence}

Run from the extracted toolkit root. Choose a new filename in a private directory.

```sh
bash scripts/44-reporting/generate-cluster-health-report.sh --context kind-demo --output html --output-file health-before.html
```

Windows Command Prompt

```bat
scripts\44-reporting\generate-cluster-health-report.bat --context kind-demo --output html --output-file health-before.html
```

Record the context, namespace, time zone, affected request, first error, latest deployment revision and any recent change. Redact personal data, tokens, cookies and private infrastructure details. After an approved fix, repeat the **same request** and save a second report with a new filename. Confirm readiness stays stable and restart counts stop increasing. Close tunnels and log streams.

## Official references {#references}

[Kubernetes application debugging](https://kubernetes.io/docs/tasks/debug/debug-application/) · [Service debugging](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/) · [kubectl logs](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/) · [Helm](https://helm.sh/docs/helm/) · [Istio proxy inspection](https://istio.io/latest/docs/ops/diagnostic-tools/proxy-cmd/) · [Keycloak OIDC](https://www.keycloak.org/securing-apps/oidc-layers) · [KEDA](https://keda.sh/docs/2.21/troubleshooting/) · [Azure CLI](https://learn.microsoft.com/cli/azure/aks) · [Prometheus queries](https://prometheus.io/docs/prometheus/latest/querying/basics/)
