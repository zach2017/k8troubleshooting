# First run

**Troubleshooting commands** · [Open the searchable field guide](docs/Kubernetes-Troubleshooting-Commands.html) or [read the Markdown version](docs/Kubernetes-Troubleshooting-Commands.md). Use the section menu or browser search to find a symptom.

Extract the ZIP. Open a terminal inside k8s-platform-toolkit. Start with read-only discovery. Python 3.10 or newer, kubectl and Helm 3 should be on PATH. For CMD install the Windows Python launcher or make python.exe available. A kubeconfig for an existing cluster is needed only for live operations.

## 1 · Check your tools and target

Linux or macOS

```bash
bash scripts/00-prerequisites/check-prerequisites.sh
bash scripts/03-contexts/list-contexts.sh
bash scripts/07-pods/get-pods.sh --help
bash scripts/07-pods/get-pods.sh --context kind-demo --all-namespaces
bash scripts/44-reporting/generate-cluster-health-report.sh --context kind-demo --output html --output-file health.html
```

Windows Command Prompt

```bat
scripts\00-prerequisites\check-prerequisites.bat
scripts\03-contexts\list-contexts.bat
scripts\07-pods\get-pods.bat /?
scripts\07-pods\get-pods.bat --context kind-demo --all-namespaces
scripts\44-reporting\generate-cluster-health-report.bat --context kind-demo --output html --output-file health.html
```

Replace kind-demo with the context printed for your cluster. If macOS removed executable permissions, run the files with bash as shown. No cluster yet? Open SCRIPT-INDEX.html or add --dry-run.

## 2 · Test one simple workload

Use an existing personal namespace such as sandbox. Check each preview before removing --dry-run.

```bash
bash scripts/06-deployments/create-deployment.sh --context kind-demo --namespace sandbox --name hello --image nginxinc/nginx-unprivileged --tag 1.28-alpine --port 8080 --dry-run
bash scripts/10-services/create-clusterip-service.sh --context kind-demo --namespace sandbox --deployment hello --service hello --port 8080 --target-port 8080 --dry-run
bash scripts/06-deployments/get-deployment-status.sh --context kind-demo --namespace sandbox --deployment hello
bash scripts/10-services/get-service-endpoints.sh --context kind-demo --namespace sandbox --service hello
bash scripts/10-services/port-forward-service.sh --context kind-demo --namespace sandbox --service hello --port 8080 --target-port 8080
```

Open http://127.0.0.1:8080 and expect the welcome page. Press Ctrl+C to close the tunnel. Use delete-service and delete-deployment with the same names and namespace when finished.

## 3 · Full Kind lab

Only use a disposable, empty Kind cluster named demo, context kind-demo, with a default StorageClass and Internet access. Use a private writable folder. Install Docker, Kind, OpenSSL 3, Java 25 with keytool, Helm 3 and kubectl. Plan for seven application builds, PostgreSQL, Istio and Keycloak. Budget at least 8 GiB of available Docker memory as a starting estimate. No installed Istio or KEDA should be present. Avoid custom profile overrides.

```bash
bash scripts/46-demos/run-complete-demo.sh --profile kind --context kind-demo --timeout 1200
```

Windows equivalent

```bat
scripts\46-demos\run-complete-demo.bat --profile kind --context kind-demo --timeout 1200
```

Confirm once to build images, load them into Kind, create namespaces and secrets, install charts and deploy the applications. This single-use orchestration stops on failure. It does not resume or roll back. Preserve lab-tls in the working directory. A partial installation may require manual repair or a fresh disposable cluster. Never copy lab-tls into Git.

Map these lab names on your computer to loopback in the hosts file. Use an editor with the required OS permissions. On macOS/Linux use /etc/hosts. On Windows use %SystemRoot%\System32\drivers\etc\hosts.

```
127.0.0.1 home.demo.local app.demo.local admin.demo.local api.demo.local keycloak.demo.local
```

```bash
bash scripts/10-services/port-forward-service.sh --context kind-demo --namespace istio-ingress --service istio-ingress --port 8443 --target-port 443
```

Leave the tunnel open. In a second terminal test with curl --cacert lab-tls/ca.crt https://home.demo.local:8443/. Use a dedicated test browser profile that trusts only the lab CA for this exercise. Never install the private key. Open https://home.demo.local:8443/ and select View products. Use admin, developer, user1 or viewer with the corresponding lab-tls/USERNAME.password file. Keep passwords private. The admin should be able to open the administration site without entering a second password. A viewer should receive a denial there.

## 4 · Existing AKS or generic cluster

```bash
bash scripts/19-azure-aks/get-azure-account.sh
bash scripts/19-azure-aks/list-aks-clusters.sh --subscription YOUR-SUBSCRIPTION
bash scripts/19-azure-aks/get-aks-istio-status.sh --resource-group rg-demo --cluster aks-demo
bash scripts/19-azure-aks/get-aks-keda-status.sh --resource-group rg-demo --cluster aks-demo
bash scripts/19-azure-aks/get-aks-credentials.sh --resource-group rg-demo --cluster aks-demo --dry-run
```

Acquiring credentials can change the active context. Check the account and subscription first. Use kubelogin if the Entra configuration requires it. Private clusters need a network path and private DNS. For any existing cluster, use individual scripts with its explicit context. Reuse managed controllers. Supply registry images and adapt hostnames, trust, storage, gateway labels, tenant permissions and network policies. See docs/Operations.md.
