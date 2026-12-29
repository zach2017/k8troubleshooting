"""Task registry. A command is a vector of literal words and typed placeholders."""

import json, re, shlex
from pathlib import Path

root = Path(__file__).resolve().parents[1]
tasks = {}


def add(name, cmd, risk="read", note="", ns="", pattern=""):
    tasks[name] = dict(
        group=g,
        cmd=shlex.split(cmd),
        risk=risk,
        note=note or name.replace("-", " ").capitalize() + ".",
        namespace=ns,
        pattern=pattern,
    )


def many(rows, prefix="", risk="read"):
    for line in rows.strip().splitlines():
        n, c = line.split(" ", 1)
        add(n, prefix + c, risk)


def gets(rows):
    for item in rows.split():
        n, _, t = item.partition("=")
        add("get-" + n, "k get " + (t or n) + " -o wide")


def component(n, ns, deploy, service=None):
    for s, c in [
        ("status", "get deployment " + deploy),
        ("pods", "get pods"),
        ("logs", "logs deployment/" + deploy),
        ("errors", "get events --field-selector type=Warning"),
        ("service", "get svc " + (service or deploy)),
    ]:
        add("get-" + n + "-" + s, "k " + c, ns=ns)
    add(
        "port-forward-" + n,
        "k port-forward svc/" + (service or deploy) + " {port}:{target-port}",
        ns=ns,
    )


g = "00-prerequisites"
for t, c in {
    "kubectl": "kubectl version --client",
    "helm": "helm version",
    "docker": "docker version",
    "kind": "kind version",
    "azure-cli": "az version",
    "kubelogin": "kubelogin --version",
    "istioctl": "istioctl version --remote=false",
    "java": "java -version",
    "maven": "mvn -v",
    "openssl": "openssl version",
    "jq": "jq --version",
    "yq": "yq --version",
    "curl": "curl --version",
    "powershell": "pwsh --version",
    "git": "git version",
    "kubeconfig": "kubectl config current-context",
    "cluster-access": "k get --raw=/readyz",
    "required-permissions": "k auth can-i --list",
    "registry-access": "docker manifest inspect {image}:{tag}",
}.items():
    add("check-" + t, c)
add(
    "check-prerequisites",
    "@tools",
    note="Find installed commands on PATH and report missing core tools.",
)
g = "01-configuration"
add(
    "get-profile",
    "@profile",
    note="Show non-sensitive environment settings and resolved namespace.",
)
g = "02-cluster"
many(
    """
get-cluster-status get --raw=/readyz?verbose
get-cluster-info cluster-info
get-cluster-version version
get-cluster-capacity get nodes -o custom-columns=NODE:.metadata.name,CPU:.status.allocatable.cpu,MEMORY:.status.allocatable.memory,PODS:.status.allocatable.pods
get-cluster-usage top nodes
get-cluster-events get events -A --sort-by=.metadata.creationTimestamp
get-cluster-warnings get events -A --field-selector type=Warning
get-cluster-resources get all -A
get-cluster-api-resources api-resources
get-cluster-api-versions api-versions
get-cluster-crds get crd
get-cluster-dns-status get pods -n kube-system -l k8s-app=kube-dns
get-cluster-metrics top pods -A
get-cluster-resource-quotas get resourcequota -A
get-cluster-limit-ranges get limitrange -A
check-api-server get --raw=/livez
get-control-plane-status get --raw=/readyz?verbose
check-metrics-server get apiservice v1beta1.metrics.k8s.io
check-cluster-permissions auth can-i --list
""",
    "k ",
)
for n in ["scheduler", "controller-manager", "etcd", "core-dns"]:
    add(
        "check-" + n + ("-status" if n == "etcd" else ""),
        "k get pods -n kube-system -l "
        + (
            "k8s-app=kube-dns"
            if n == "core-dns"
            else "component=" + ("" if n == "etcd" else "kube-") + n
        ),
        note="List visible system pods. Empty results may indicate a managed control plane.",
    )
g = "03-contexts"
many(
    """
get-current-context current-context
list-contexts get-contexts
describe-context get-contexts {context}
list-clusters get-clusters
""",
    "kubectl config ",
)
add("switch-context", "kubectl config use-context {context}", "change")
g = "04-namespaces"
many(
    """
list-namespaces get ns
describe-namespace describe namespace {namespace}
get-namespace-status get ns {namespace}
get-namespace-resources get all
get-namespace-events get events
get-namespace-errors get events --field-selector type=Warning
get-namespace-usage top pods
get-namespace-quota get resourcequota
check-istio-injection get namespace {namespace} --show-labels
""",
    "k ",
)
many(
    """
create-namespace create namespace {namespace}
label-namespace label namespace {namespace} {label} --overwrite
remove-namespace-label label namespace {namespace} {key}-
enable-istio-injection label namespace {namespace} istio-injection=enabled --overwrite
disable-istio-injection label namespace {namespace} istio-injection=disabled --overwrite
switch-namespace config set-context {context} --namespace {namespace}
""",
    "k ",
    "change",
)
add("delete-namespace", "k delete ns {namespace}", "delete")
g = "05-nodes"
gets("nodes")
many(
    """
get-node-details get node {node} -o wide
describe-node describe node {node}
get-node-status get node {node}
get-node-usage top node {node}
get-node-pods get pods -A --field-selector spec.nodeName={node}
get-node-events get events -A --field-selector involvedObject.name={node}
get-node-labels get node {node} --show-labels
get-node-taints get node {node} -o jsonpath={.spec.taints}
get-node-conditions get node {node} -o jsonpath={.status.conditions}
get-node-capacity get node {node} -o jsonpath={.status.capacity}
watch-nodes get nodes -w
""",
    "k ",
)
many(
    """
label-node label node {node} {label} --overwrite
remove-node-label label node {node} {key}-
taint-node taint nodes {node} {taint}
remove-node-taint taint nodes {node} {key}-
cordon-node cordon {node}
uncordon-node uncordon {node}
""",
    "k ",
    "change",
)
add(
    "drain-node",
    "k drain {node} --ignore-daemonsets --timeout={timeout}s",
    "delete",
    "Evict workloads while respecting disruption budgets. Check spare capacity first.",
)
g = "06-deployments"
gets(
    "deployments replicasets statefulsets daemonsets jobs cronjobs pod-disruption-budgets=pdb"
)
many(
    """
get-deployment-status rollout status deployment/{deployment} --timeout={timeout}s
describe-deployment describe deploy {deployment}
get-deployment-images get deploy {deployment} -o jsonpath={.spec.template.spec.containers[*].image}
get-deployment-replicas get deploy {deployment} -o jsonpath={.status.readyReplicas}
get-deployment-history rollout history deploy/{deployment}
get-deployment-events get events --field-selector involvedObject.name={deployment}
get-deployment-errors get events --field-selector involvedObject.name={deployment},type=Warning
get-deployment-yaml get deploy {deployment} -o yaml
wait-for-deployment wait deployment/{deployment} --for=condition=Available --timeout={timeout}s
watch-deployment get deploy {deployment} -w
get-failed-jobs get jobs --field-selector status.successful=0
""",
    "k ",
)
many(
    """
create-deployment create deployment {name} --image={image}:{tag} --replicas={replicas} --port={port}
apply-deployment apply -f {file}
update-deployment-image set image deployment/{deployment} {container}={image}:{tag}
restart-deployment rollout restart deployment/{deployment}
scale-deployment scale deployment/{deployment} --replicas={replicas}
pause-deployment rollout pause deployment/{deployment}
resume-deployment rollout resume deployment/{deployment}
rollback-deployment rollout undo deployment/{deployment}
create-job create job {name} --image={image}:{tag}
run-cronjob create job {name} --from=cronjob/{cronjob}
""",
    "k ",
    "change",
)
for verb, v in [("suspend", "true"), ("resume", "false")]:
    add(
        verb + "-cronjob",
        """k patch cronjob {name} --type=merge -p '{"spec":{"suspend":""" + v + "}}'",
        "change",
    )
add("delete-deployment", "k delete deployment {deployment}", "delete")
g = "07-pods"
gets("pods")
many(
    """
get-pod-status get pod {pod}
get-pod-details get pod {pod} -o wide
describe-pod describe pod {pod}
get-pod-yaml get pod {pod} -o yaml
get-pod-resource-usage top pod {pod} --containers
get-pod-events get events --field-selector involvedObject.name={pod}
get-pod-errors get events --field-selector type=Warning,involvedObject.name={pod}
wait-for-pod wait pod/{pod} --for=condition=Ready --timeout={timeout}s
watch-pods get pods -w
port-forward-pod port-forward pod/{pod} {port}:{target-port}
""",
    "k ",
)
for n, path in zip(
    "containers images ip node ports restarts conditions probes security-context service-account volume-mounts termination-reasons".split(),
    "spec.containers[*].name spec.containers[*].image status.podIP spec.nodeName spec.containers[*].ports status.containerStatuses[*].restartCount status.conditions spec.containers[*].readinessProbe spec.securityContext spec.serviceAccountName spec.containers[*].volumeMounts status.containerStatuses[*].lastState".split(),
):
    add("get-pod-" + n, "k get pod {pod} -o jsonpath={." + path + "}")
for x in ["Running", "Pending", "Failed"]:
    add("get-" + x.lower() + "-pods", "k get pods --field-selector status.phase=" + x)
for n, v in [
    ("crashloop-pods", "CrashLoopBackOff"),
    ("image-pull-errors", "ImagePullBackOff|ErrImagePull"),
    ("oom-killed-pods", "OOMKilled"),
    ("terminating-pods", "deletionTimestamp"),
    (
        "unhealthy-pods",
        "CrashLoopBackOff|ImagePullBackOff|ErrImagePull|Pending|Failed|OOMKilled|CreateContainerConfigError",
    ),
]:
    add("get-" + n, "k get pods -o json", pattern=v)
add("delete-pod", "k delete pod {pod}", "delete")
g = "08-logs"
for n, v in [
    ("pod", "{pod}"),
    ("container", "{pod} -c {container}"),
    ("previous", "{pod} --previous"),
    ("deployment", "deployment/{deployment} --all-pods=true --prefix"),
    ("namespace", "-l {selector} --prefix"),
    ("init-container", "{pod} -c {container}"),
    ("istio-proxy", "{pod} -c istio-proxy"),
    ("java", "deployment/{deployment}"),
    ("ingress", "deployment/istio-ingress"),
]:
    add(
        "get-" + n + "-logs",
        "k logs " + v,
        note="Read container output. Use --since 30m to limit history. Logs may contain private data.",
    )
for n in [
    "follow-logs",
    "search-logs",
    "export-logs",
    "get-application-errors",
    "get-recent-errors",
]:
    add(
        n,
        "k logs {pod}" + (" -f" if n == "follow-logs" else ""),
        pattern="error|exception|fatal|failed" if "errors" in n else "",
    )
g = "09-errors"
many(
    """
get-warning-events get events --field-selector type=Warning
get-failed-events get events --field-selector reason=Failed
export-events get events -o json
get-restart-history get pods -o custom-columns=NAME:.metadata.name,RESTARTS:.status.containerStatuses[*].restartCount,REASON:.status.containerStatuses[*].lastState.terminated.reason
""",
    "k ",
)
g = "10-services"
gets("services endpoint-slices=endpointslices")
many(
    """
get-service-status get svc {service}
describe-service describe service {service}
get-service-endpoints get endpointslice -l kubernetes.io/service-name={service} -o wide
get-service-selectors get svc {service} -o jsonpath={.spec.selector}
get-service-ports get svc {service} -o jsonpath={.spec.ports}
get-service-external-ip get svc {service} -o jsonpath={.status.loadBalancer.ingress}
port-forward-service port-forward svc/{service} {port}:{target-port}
""",
    "k ",
)
for t in ["ClusterIP", "NodePort", "LoadBalancer", "Headless"]:
    add(
        "create-" + t.lower() + "-service",
        "k expose deployment {deployment} --name={service} --port={port} --target-port={target-port} "
        + ("--cluster-ip=None" if t == "Headless" else "--type=" + t),
        "change",
        "Expose a deployment. LoadBalancer may create billable public infrastructure.",
    )
add("delete-service", "k delete svc {service}", "delete")
g = "11-networking"
gets(
    "ingress ingress-classes=ingressclasses gateway-classes=gatewayclasses gateways=gateways.gateway.networking.k8s.io http-routes=httproutes network-policies=networkpolicies"
)
many(
    """
describe-ingress describe ingress {name}
check-dns-resolution exec {pod} -- nslookup {host}
check-service-connectivity exec {pod} -- curl -fsS --max-time 10 http://{service}:{port}/
check-tcp-port exec {pod} -- nc -z -w 5 {host} {port}
""",
    "k ",
)
for scheme in ["http", "https"]:
    add(
        "check-" + scheme + "-endpoint",
        "curl -fsS --max-time 15 " + scheme + "://{host}:{port}/",
    )
for n, i in [
    ("curl", "curlimages/curl:8.15.0"),
    ("dns", "busybox:1.37.0"),
    ("network", "busybox:1.37.0"),
    ("mesh", "curlimages/curl:8.15.0"),
    ("nonmesh", "curlimages/curl:8.15.0"),
]:
    add(
        "deploy-" + n + "-test-pod",
        "k run test-"
        + n
        + " --image="
        + i
        + " --restart=Never --labels=toolkit=test"
        + (
            ",sidecar.istio.io/inject=" + str(n == "mesh").lower()
            if "mesh" in n
            else ""
        )
        + " --command -- sleep 3600",
        "change",
    )
add("delete-test-pod", "k delete pod -l toolkit=test", "delete")
g = "12-storage"
gets(
    "storage-classes=storageclasses persistent-volumes=pv persistent-volume-claims=pvc volume-snapshots=volumesnapshots"
)
many(
    """
describe-persistent-volume describe pv {name}
describe-persistent-volume-claim describe pvc {name}
get-unbound-volumes get pv --field-selector status.phase!=Bound
""",
    "k ",
)
g = "13-configmaps"
gets("configmaps")
add("describe-configmap", "k describe cm {name}")
add("export-configmap", "k get cm {name} -o yaml")
add("create-configmap-from-file", "k create cm {name} --from-file={file}", "change")
g = "14-secrets"
add("get-secrets", "k get secrets -o custom-columns=NAME:.metadata.name,TYPE:.type")
for n in ["get-secret-metadata", "get-secret-keys", "check-secret-exists"]:
    add(n, "k describe secret {name}")
many(
    """
create-secret-from-file create secret generic {name} --from-file={file}
create-secret-from-env create secret generic {name} --from-env-file={file}
create-tls-secret create secret tls {name} --cert={cert} --key={file}
""",
    "k ",
    "change",
)
g = "15-rbac"
gets(
    "service-accounts=sa roles cluster-roles=clusterroles role-bindings=rolebindings cluster-role-bindings=clusterrolebindings"
)
many(
    """
check-user-permission auth can-i {verb} {resource}
check-service-account-permission auth can-i {verb} {resource} --as=system:serviceaccount:{namespace}:{name}
check-current-user auth whoami
get-effective-permissions auth can-i --list
""",
    "k ",
)
add("create-service-account", "k create sa {name}", "change")
for n, t in [
    ("network-policy", "networkpolicy"),
    ("persistent-volume-claim", "pvc"),
    ("volume-snapshot", "volumesnapshot"),
    ("configmap", "cm"),
    ("secret", "secret"),
    ("role", "role"),
    ("role-binding", "rolebinding"),
    ("cluster-role", "clusterrole"),
    ("cluster-role-binding", "clusterrolebinding"),
]:
    g = {
        "networkpolicy": "11-networking",
        "pvc": "12-storage",
        "volumesnapshot": "12-storage",
        "cm": "13-configmaps",
        "secret": "14-secrets",
    }.get(t, "15-rbac")
    if n != "secret":
        add(
            "create-" + n,
            "k create -f {file}",
            "change",
            "Create from a reviewed "
            + n
            + " manifest. The file controls the resource type and scope.",
        )
    add("delete-" + n, "k delete " + t + " {name}", "delete")
g = "16-helm"
many("""
get-helm-version helm version
list-helm-repositories helm repo list
search-helm-chart helm search repo {chart}
get-helm-chart-versions helm search repo {chart} --versions
get-helm-default-values helm show values {chart}
list-helm-releases h list
get-helm-release-status h status {release}
get-helm-release-history h history {release}
lint-helm-chart helm lint {chart}
template-helm-chart helm template {release} {chart} -f {values}
""")
many(
    """
add-helm-repository helm repo add {name} {url}
update-helm-repositories helm repo update
remove-helm-repository helm repo remove {name}
download-helm-chart helm pull {chart} --version {chart-version}
install-helm-chart h install {release} {chart} --version {chart-version} -f {values} --wait
upgrade-helm-chart h upgrade {release} {chart} --version {chart-version} -f {values} --wait
test-helm-release h test {release}
package-helm-chart helm package {chart}
""",
    risk="change",
)
add("rollback-helm-release", "h rollback {release} {revision}", "delete")
add("uninstall-helm-release", "h uninstall {release}", "delete")
g = "17-docker"
many(
    """
get-docker-status info
get-docker-version version
get-docker-images images
get-docker-containers ps -a
get-docker-networks network ls
get-docker-disk-usage system df
inspect-docker-image image inspect {image}:{tag}
get-image-digest image inspect --format={{.RepoDigests}} {image}:{tag}
""",
    "docker ",
)
many(
    """
build-docker-image build -t {image}:{tag} -f {file} {directory}
build-multiarch-image buildx build --platform linux/amd64,linux/arm64 -t {image}:{tag} --push {directory}
tag-docker-image tag {image}:{tag} {registry}/{image}:{tag}
push-docker-image push {image}:{tag}
pull-docker-image pull {image}:{tag}
save-docker-image save -o {file} {image}:{tag}
load-docker-image load -i {file}
""",
    "docker ",
    "change",
)
g = "18-kind"
many("""
list-kind-clusters kind get clusters
get-kind-nodes kind get nodes --name {cluster}
get-kind-cluster-status kubectl --context kind-{cluster} get nodes
check-kind-network docker network inspect kind
check-kind-port-mappings docker port {cluster}-control-plane
check-kind-registry docker port kind-registry
""")
many(
    """
load-image-into-kind kind load docker-image {image}:{tag} --name {cluster}
load-image-archive-into-kind kind load image-archive {file} --name {cluster}
create-local-registry docker run -d --restart=always -p 127.0.0.1:5001:5000 --name kind-registry registry:2.8.3
connect-kind-registry docker network connect kind kind-registry
""",
    risk="change",
)
g = "19-azure-aks"
many(
    """
check-azure-login account show
get-azure-account account show
list-azure-subscriptions account list
list-azure-resource-groups group list
list-aks-clusters aks list
get-aks-node-pools aks nodepool list -g {resource-group} --cluster-name {cluster}
get-aks-node-pool-status aks nodepool show -g {resource-group} --cluster-name {cluster} -n {node-pool}
get-aks-upgrade-versions aks get-upgrades -g {resource-group} -n {cluster}
get-aks-loadbalancers network lb list -g {resource-group}
get-aks-public-ips network public-ip list -g {resource-group}
get-aks-activity-logs monitor activity-log list -g {resource-group}
list-acr-registries acr list
get-acr-info acr show -n {registry}
check-acr-access acr check-health -n {registry}
list-acr-repositories acr repository list -n {registry}
list-acr-tags acr repository show-tags -n {registry} --repository {image}
get-azure-keyvault-info keyvault show -n {key-vault}
""",
    "az ",
)
for n, q in dict(
    cluster_info="@",
    cluster_status="provisioningState",
    cluster_version="kubernetesVersion",
    node_pool_capacity="agentPoolProfiles",
    network_profile="networkProfile",
    managed_identity="identity",
    oidc_issuer="oidcIssuerProfile",
    addons="addonProfiles",
    monitoring_status="azureMonitorProfile",
    istio_status="serviceMeshProfile",
    keda_status="workloadAutoScalerProfile.keda",
    private_cluster="apiServerAccessProfile",
    workload_identity="securityProfile.workloadIdentity",
    azure_rbac="aadProfile",
    disk_csi="storageProfile.diskCSIDriver",
    file_csi="storageProfile.fileCSIDriver",
).items():
    add(
        (
            "check-"
            if n.startswith(("private", "workload", "azure", "disk", "file"))
            else "get-"
        )
        + "aks-"
        + n.replace("_", "-"),
        "az aks show -g {resource-group} -n {cluster} --query " + q,
    )
many(
    """
azure-login az login --use-device-code
azure-logout az logout
set-azure-subscription az account set --subscription {subscription}
get-aks-credentials az aks get-credentials -g {resource-group} -n {cluster}
convert-aks-kubeconfig kubelogin convert-kubeconfig -l azurecli
login-acr az acr login -n {registry}
build-acr-image az acr build -r {registry} -t {image}:{tag} -f {file} {directory}
push-acr-image docker push {registry}.azurecr.io/{image}:{tag}
check-aks-acr-integration az aks check-acr -g {resource-group} -n {cluster} --acr {registry}.azurecr.io
""",
    risk="change",
)
add("get-aks-storage-classes", "k get storageclass")
add("check-aks-connectivity", "k get nodes")
g = "20-istio"
many("""
get-istio-version i version
detect-istio-installation k get deploy -A -l app=istiod
get-istio-status i proxy-status
get-istio-components k get pods -n istio-system
get-istio-crds k get crd -l app=istio
get-istio-revisions k get deployment -A -L istio.io/rev -l app=istiod
get-istio-proxies i proxy-status
get-istio-proxy-status i proxy-status
get-istio-errors k get events -n istio-system --field-selector type=Warning
analyze-istio i analyze
verify-istio-base k get crd gateways.networking.istio.io
verify-istiod k rollout status deploy/istiod -n istio-system
verify-istio-gateway k rollout status deploy/istio-ingress -n istio-ingress
verify-sidecars k get pods -o custom-columns=NAME:.metadata.name,CONTAINERS:.spec.containers[*].name
""")
for t in "listeners routes clusters endpoints certificates proxy-config".split():
    add(
        "get-istio-" + t,
        "i proxy-config "
        + {"certificates": "secret", "proxy-config": "all"}.get(t, t)
        + " {pod}",
    )
for g, words in [
    (
        "21-istio-routing",
        "istio-gateway=gateways.networking.istio.io virtual-service=virtualservices destination-rule=destinationrules service-entry=serviceentries http-route=httproutes",
    ),
    (
        "22-istio-security",
        "request-authentication=requestauthentications authorization-policy=authorizationpolicies peer-authentication=peerauthentications",
    ),
    (
        "32-keda",
        "scaled-object=scaledobjects scaled-job=scaledjobs trigger-authentication=triggerauthentications",
    ),
    ("33-autoscaling", "hpa=hpa"),
    ("34-prometheus", "service-monitor=servicemonitors"),
    (
        "38-certificates",
        "certificate=certificates issuer=issuers cluster-issuer=clusterissuers",
    ),
]:
    for w in words.split():
        n, t = w.split("=")
        add(
            "get-"
            + n
            + (
                ""
                if n
                in [
                    "hpa",
                    "peer-authentication",
                    "request-authentication",
                    "trigger-authentication",
                ]
                else "ies"
                if False
                else "s"
            )
            if n != "authorization-policy"
            else "get-authorization-policies",
            "k get " + t,
        )
        add("describe-" + n, "k describe " + t + " {name}")
        add(
            "create-" + n,
            "k apply -f {file}",
            "change",
            "Apply a reviewed "
            + n
            + " manifest. Verify its kind, namespace and name first.",
        )
        add("delete-" + n, "k delete " + t + " {name}", "delete")
g = "23-mtls"
many("""
get-mtls-status k get peerauthentications -A
get-destination-rule-tls k get destinationrules -o yaml
get-proxy-certificates i proxy-config secret {pod}
get-workload-identity k get pod {pod} -o jsonpath={.spec.serviceAccountName}
get-certificate-expiration openssl x509 -in {cert} -noout -dates
verify-certificate-san openssl x509 -in {cert} -noout -ext subjectAltName
verify-certificate-expiration openssl x509 -in {cert} -noout -checkend 86400
validate-certificate-chain openssl verify -CAfile {ca} {cert}
""")
for m in ["strict", "permissive"]:
    add(
        "enable-mtls-" + m,
        "@peer " + m.upper(),
        "change",
        "Set namespace PeerAuthentication. Review all non-mesh callers before enforcement.",
    )
add(
    "create-demo-ca",
    "@tls",
    "change",
    "Generate an isolated lab CA, server and client certificates and Java stores in a new directory.",
)
g = "24-keycloak"
component("keycloak", "identity", "keycloak")
add("restart-keycloak", "k rollout restart deploy/keycloak", "change", ns="identity")
add(
    "scale-keycloak",
    "k scale deploy/keycloak --replicas={replicas}",
    "change",
    ns="identity",
)
for n, path in [
    ("discovery", "/.well-known/openid-configuration"),
    ("jwks", "/protocol/openid-connect/certs"),
]:
    add("check-keycloak-" + n, "curl -fsS {issuer}" + path)
g = "28-postgresql"
for n, c in [
    ("status", "get sts postgresql"),
    ("pods", "get pods -l app=postgresql"),
    ("service", "get svc postgresql"),
    ("storage", "get pvc"),
    ("logs", "logs sts/postgresql"),
    ("errors", "get events --field-selector type=Warning"),
    (
        "connections",
        'exec postgresql-0 -- psql -U keycloak -d keycloak -c "select count(*) from pg_stat_activity"',
    ),
]:
    add("get-postgresql-" + n, "k " + c, ns="database")
add(
    "check-postgresql-readiness",
    "k exec postgresql-0 -- pg_isready -U keycloak",
    ns="database",
)
add(
    "list-postgresql-databases",
    "k exec postgresql-0 -- psql -U keycloak -l",
    ns="database",
)
add(
    "port-forward-postgresql",
    "k port-forward svc/postgresql {port}:5432",
    ns="database",
)
g = "29-java-build"
apps = sorted(
    p.name
    for p in (root / "applications").iterdir()
    if p.is_dir() and p.name.startswith("java-")
)
for n, c in [
    ("clean", "clean"),
    ("compile", "compile"),
    ("test", "test"),
    ("package", "package"),
]:
    add(n + "-java-project", "mvn -f {root}/applications/{name}/pom.xml " + c, "change")
many(
    """
build-java-application mvn -f {root}/applications/{name}/pom.xml clean package
run-java-application java -jar {root}/applications/{name}/target/app.jar
build-java-docker-image docker build -t {image}:{tag} {root}/applications/{name}
push-java-docker-image docker push {image}:{tag}
load-java-image-kind kind load docker-image {image}:{tag} --name {cluster}
""",
    risk="change",
)
g = "30-java-deploy"
for a in apps:
    add(
        "deploy-" + a,
        "h upgrade --install "
        + a
        + " {root}/helm/java-application --set-string name="
        + a
        + " --set-string image={image}:{tag} --set replicas={replicas} --wait",
        "change",
    )
add("get-java-application-status", "k get deploy {deployment}")
add("get-java-application-logs", "k logs deploy/{deployment}")
add("delete-java-application", "h uninstall {release}", "delete")
g = "32-keda"
component("keda", "keda", "keda-operator")
many("""
detect-keda-installation k get deploy -A -l app.kubernetes.io/name=keda-operator
get-keda-operator-status k get deploy keda-operator -n keda
get-keda-metrics-server k get apiservice v1beta1.external.metrics.k8s.io
get-keda-webhook-status k get validatingwebhookconfigurations
get-keda-metrics k get --raw=/apis/external.metrics.k8s.io/v1beta1
watch-keda-scaling k get scaledobjects -w
""")
for n, v in [("pause", '="true"'), ("resume", "-")]:
    add(
        n + "-scaled-object",
        "k annotate scaledobject {name} autoscaling.keda.sh/paused"
        + v
        + " --overwrite",
        "change",
    )
g = "33-autoscaling"
add("watch-hpa", "k get hpa -w")
add("get-resource-metrics", "k top pods")
add("watch-replica-count", "k get deploy {deployment} -w")
g = "34-prometheus"
for n, route in [
    ("targets", "targets"),
    ("rules", "rules"),
    ("alerts", "alerts"),
    ("metrics", "label/__name__/values"),
]:
    add("get-prometheus-" + n, "curl -fsS {prometheus}/api/v1/" + route)
add(
    "query-prometheus",
    "curl -fsSG {prometheus}/api/v1/query --data-urlencode query={query}",
)
add(
    "query-prometheus-range",
    "curl -fsSG {prometheus}/api/v1/query_range --data-urlencode query={query} --data-urlencode start={start} --data-urlencode end={end} --data-urlencode step={step}",
)
add("get-pod-monitors", "k get podmonitors")
for n, ns, d in [
    ("grafana", "monitoring", "grafana"),
    ("kiali", "istio-system", "kiali"),
    ("cert-manager", "cert-manager", "cert-manager"),
]:
    g = {
        "grafana": "35-grafana",
        "kiali": "36-kiali",
        "cert-manager": "38-certificates",
    }[n]
    component(n, ns, d)
g = "34-prometheus"
add("get-prometheus-status", "k get prometheus", ns="monitoring")
add(
    "port-forward-prometheus",
    "k port-forward svc/prometheus-operated {port}:9090",
    ns="monitoring",
)
for line in """20-istio istio-base base istio-system https://istio-release.storage.googleapis.com/charts 1.29.2
20-istio istiod istiod istio-system https://istio-release.storage.googleapis.com/charts 1.29.2
20-istio istio-gateway gateway istio-ingress https://istio-release.storage.googleapis.com/charts 1.29.2 --set service.type=ClusterIP
32-keda keda keda keda https://kedacore.github.io/charts 2.21.2
34-prometheus prometheus kube-prometheus-stack monitoring https://prometheus-community.github.io/helm-charts 96.11.1 --set grafana.enabled=false
35-grafana grafana grafana monitoring https://grafana.github.io/helm-charts 10.5.15
36-kiali kiali kiali-server istio-system https://kiali.org/helm-charts 2.36.1 --set external_services.prometheus.url=http://prometheus-operated.monitoring.svc:9090
38-certificates cert-manager cert-manager cert-manager https://charts.jetstack.io v1.22.0 --set crds.enabled=true
48-optional-components metrics-server metrics-server kube-system https://kubernetes-sigs.github.io/metrics-server 3.14.0
31-sso oauth2-proxy oauth2-proxy identity https://oauth2-proxy.github.io/manifests 10.7.4 -f {values}
37-tracing opentelemetry opentelemetry-collector monitoring https://open-telemetry.github.io/opentelemetry-helm-charts 0.185.0 -f {values}
24-keycloak keycloak keycloak identity local 1
25-keycloak-realms keycloak-realm keycloak-realm identity local 1
28-postgresql postgresql postgresql database local 1
21-istio-routing istio-routing istio-routing demo local 1
22-istio-security istio-security istio-security demo local 1
32-keda keda-scaling keda-scaling scaling local 1""".splitlines():
    g, n, t, ns, repo, v, *extra = line.split()
    release = "istio-ingress" if n == "istio-gateway" else n
    chart = (
        "{root}/helm/" + t
        if repo == "local"
        else t + " --repo " + repo + " --version " + v
    )
    for op in ["install", "upgrade"]:
        add(
            op + "-" + n,
            "h "
            + op
            + " "
            + release
            + " "
            + chart
            + " --create-namespace --wait --wait-for-jobs --timeout {timeout}s "
            + " ".join(extra),
            "change",
            "Manage "
            + n
            + " using Helm. Inspect existing releases and managed add-ons first.",
            ns,
        )
    add("uninstall-" + n, "h uninstall " + release, "delete", ns=ns)
g = "39-backup"
for t in [
    "deployment",
    "service",
    "configmap",
    "networkpolicy",
    "virtualservice",
    "destinationrule",
    "scaledobject",
    "role",
    "rolebinding",
]:
    add("backup-" + t, "@backup " + t + " {name}")
    add("restore-" + t, "@restore " + t + " {file}", "delete")
g = "41-security"
for n in [
    "privileged-pods",
    "root-containers",
    "host-network-pods",
    "host-path-volumes",
    "pods-without-limits",
    "pods-without-probes",
    "public-services",
]:
    add(("check-" if n == "public-services" else "get-") + n, "@audit " + n)
g = "43-troubleshooting"
for n, c in dict(
    cluster="nodes pods deployments events services pvc",
    namespace="deployments services pods events pvc",
    deployment="deployment/{deployment} replicasets pods events",
    pod="pod/{pod} events",
    service="service/{service} endpointslices pods events",
    dns="services endpointslices events",
    network="networkpolicies services endpointslices pods",
    ingress="ingresses services endpointslices events",
    storage="pvc events",
    istio="virtualservices destinationrules gateways.networking.istio.io pods events",
    mtls="peerauthentications destinationrules authorizationpolicies pods",
    keycloak="deployment/keycloak services events",
    keda="scaledobjects hpa events",
    hpa="hpa deployments events",
    postgresql="sts/postgresql pvc events",
    prometheus="prometheus servicemonitors pods events",
    node="node/{node} events",
).items():
    add(
        "diagnose-" + n,
        "@report " + c,
        ns={
            "keycloak": "identity",
            "postgresql": "database",
            "prometheus": "monitoring",
        }.get(n, ""),
    )
g = "44-reporting"
for n, c in dict(
    cluster_health="nodes namespaces deployments pods services pvc events",
    network="networkpolicies services endpointslices ingresses",
    storage="pv pvc storageclasses",
    full_platform="nodes namespaces deployments pods services pvc events virtualservices peerauthentications scaledobjects hpa",
    security="roles rolebindings serviceaccounts networkpolicies authorizationpolicies",
    error="events pods",
).items():
    add("generate-" + n.replace("_", "-") + "-report", "@report " + c)
g = "46-demos"
add(
    "run-complete-demo",
    "@demo",
    "change",
    "Install a fresh, dedicated Kind lab. Requires Docker, Kind, kubectl, Helm, OpenSSL, keytool and Python.",
)
add(
    "verify-complete-demo",
    "@report nodes pods deployments services events peerauthentications scaledobjects",
)
add("list-scripts", "@index")
add("search-scripts", "@index {query}")
(root / "config/tasks.json").write_text(json.dumps(tasks, indent=2))
print(len(tasks))
g = "25-keycloak-realms"
for n, op in [
    ("list-keycloak-realms", "realms"),
    ("list-keycloak-groups", "groups"),
    ("list-keycloak-roles", "roles"),
    ("list-keycloak-users", "users"),
    ("list-keycloak-clients", "clients"),
    ("create-keycloak-role", "role"),
    ("create-keycloak-group", "group"),
    ("enable-keycloak-user", "enable"),
    ("disable-keycloak-user", "disable"),
    ("logout-keycloak-user", "logout"),
]:
    read = n.startswith("list")
    add(
        n,
        "@kc " + op + ("" if read else " {name}"),
        "read" if read else "change",
        "Admin REST operation using KC_CONFIG and KC_URL. Requires a protected local credentials directory.",
    )
g = "31-sso"
for n, c in [
    ("check-oidc-discovery", "/.well-known/openid-configuration"),
    ("check-jwks", "/protocol/openid-connect/certs"),
]:
    add(n, "curl -fsS {issuer}" + c)
for n, h, path in [
    ("test-public-home", "home", "/"),
    ("test-protected-page", "app", "/"),
    ("test-api-authentication", "api", "/api/products"),
]:
    add(
        n,
        "curl -sS --cacert {ca} -o {null} -w %{http_code} https://"
        + h
        + ".demo.local:8443"
        + path,
    )
g = "47-airgap"
many(
    """
mirror-container-images docker image push {registry}/{image}:{tag}
mirror-helm-charts helm push {file} oci://{registry}
import-image-archives docker load -i {file}
export-image-archives docker save -o {file} {image}:{tag}
""",
    risk="change",
)
g = "42-testing"
for name, command in [
    ("run-unit-tests", "tests/test_cli.py"),
    ("validate-script-parity", "tests/parity.py"),
    ("generate-script-index", "tools/generate.py"),
]:
    add(name, "@python " + command, "change" if name.startswith("generate") else "read")
for name, c in [
    ("get-cluster-health", "diagnose-cluster"),
    ("generate-cluster-report", "generate-cluster-health-report"),
    ("get-cluster-errors", "get-cluster-warnings"),
    ("check-cluster-connectivity", "check-api-server"),
    ("check-sidecar-injection", "check-istio-injection"),
    ("get-termination-reasons", "get-pod-termination-reasons"),
    ("get-java-application-errors", "get-application-errors"),
    ("get-namespace-logs", "get-namespace-logs"),
    ("get-authorization-policies", "get-authorization-policies"),
]:
    tasks[name] = tasks[c]
(root / "config/tasks.json").write_text(json.dumps(tasks, indent=2))
g = "32-keda"
add(
    "create-queue-credentials",
    "@queue",
    "change",
    "Create a random RabbitMQ password and KEDA connection Secret without displaying either.",
    "scaling",
)
add(
    "install-queue-lab",
    "h install queue-lab {root}/helm/queue-lab --wait --wait-for-jobs --timeout {timeout}s",
    "change",
    "Start the disposable RabbitMQ broker and publish sixty test messages.",
    "scaling",
)
add(
    "uninstall-queue-lab",
    "h uninstall queue-lab",
    "delete",
    "Remove the broker and discard pending test messages.",
    "scaling",
)
g = "23-mtls"
for n in ["test-mtls-success", "test-mtls-rejection", "verify-mtls"]:
    add(
        n,
        "@mesh",
        "read",
        "Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.",
    )
g = "20-istio"
add(
    "add-istio-repository",
    "helm repo add istio https://istio-release.storage.googleapis.com/charts",
    "change",
)
add("get-istio-chart-versions", "helm search repo istio/istiod --versions")
g = "32-keda"
add(
    "add-keda-repository",
    "helm repo add kedacore https://kedacore.github.io/charts",
    "change",
)
g = "21-istio-routing"
add("get-istio-gateway", "k get gateway.networking.istio.io {name}")
g = "40-restore"
for name, t in tasks.items():
    if name.startswith("restore-"):
        t["group"] = g
    if name.startswith("backup-"):
        t["note"] = (
            "Export a portable manifest. Use --output-file new.json inside a private folder. Review embedded configuration."
        )
    if name.startswith("get-keycloak-") and ("pods" in name or "errors" in name):
        t["note"] = (
            "Inspect the identity namespace, including other workloads sharing it."
        )
for n in ["get-failed-jobs", "get-unbound-volumes"]:
    tasks[n]["cmd"] = [
        "k",
        "get",
        "jobs" if n == "get-failed-jobs" else "pv",
        "-o",
        "json",
    ]
    tasks[n]["pattern"] = (
        '"failed": [1-9]'
        if n == "get-failed-jobs"
        else '"phase": "(Available|Released|Failed|Pending)"'
    )
(root / "config/tasks.json").write_text(json.dumps(tasks, indent=2))
g = "39-backup"
add(
    "backup-postgresql",
    "@db {context} {file}",
    "change",
    "Write an unencrypted custom-format dump and hash. Use a private encrypted disk.",
    "database",
)
g = "40-restore"
add(
    "restore-postgresql",
    "@db {context} {file}",
    "delete",
    "Import into an empty lab database after hash verification. Stop Keycloak first.",
    "database",
)
g = "43-troubleshooting"
for n, s in [
    ("crashloop", "pod/{pod} events"),
    ("pending-pod", "pod/{pod} pvc events"),
    ("image-pull", "pod/{pod} events"),
    ("oom", "pod/{pod} events"),
    ("probe-failure", "pod/{pod} events"),
    ("sidecar", "pod/{pod} events"),
    (
        "istio-gateway",
        "gateways.networking.istio.io virtualservices destinationrules services endpointslices",
    ),
    ("loadbalancer", "services endpointslices events"),
    ("java-startup", "deployments pods events"),
    ("certificate", "certificates certificaterequests issuers events"),
]:
    add(
        "diagnose-" + n,
        "@report " + s,
        note="Collect related resource states for "
        + n
        + ". Use describe-pod and previous logs to confirm the cause.",
    )
g = "29-java-build"
add(
    "build-all-java-applications",
    "@build",
    "change",
    "Package all seven applications with Maven and JDK 25.",
)
g = "34-prometheus"
add(
    "install-java-monitor",
    "k apply -f {root}/manifests/java-monitor.yaml",
    "change",
    ns="monitoring",
)
g = "47-airgap"
add(
    "list-required-images",
    "@images",
    note="List images referenced in local app builds and local charts. Resolve upstream charts separately.",
)
add(
    "list-required-charts",
    "@charts",
    note="List Helm repositories and version arguments used by the installer.",
)
g = "42-testing"
add(
    "run-sso-tests",
    "@python tests/browser.py",
    "change",
    "Run the Playwright sign-in smoke test with the demo admin.",
)
add(
    "run-java-tests",
    "@build",
    "change",
    "Run Maven verification in every Java project.",
)
g = "46-demos"
add("get-script-help", "@help {name}")
for n, t in tasks.items():
    if t["cmd"][0] == "k" and t["cmd"][1] == "get" and t["cmd"][2] == "secrets":
        t["note"] = "Show secret names and types only. JSON wraps the redacted table."
(root / "config/tasks.json").write_text(json.dumps(tasks, indent=2))
print("Total", len(tasks))
