# Incident checklist

**Troubleshooting commands** · [Open the searchable field guide](Kubernetes-Troubleshooting-Commands.html) or [read the Markdown version](Kubernetes-Troubleshooting-Commands.md). Use the section menu or browser search to find a symptom.

Start with get-current-context. Identify the namespace and record the first failure time. Look at one layer at a time. Each row gives a hypothesis to test. These are examples, not automatic diagnoses.

| Symptom | Evidence to collect | Decision |
|---|---|---|
| API unreachable | get-cluster-status, get-aks-network-profile | Check VPN, DNS and the selected endpoint. Private endpoints require private network access. |
| Forbidden | check-user-permission, get-effective-permissions | Confirm resource and namespace. Ask for narrow access. |
| Missing scheduler or etcd | get-control-plane-status | Managed services may hide components. Check provider health before escalating. |
| Pending | describe-pod, get-pod-events | Compare requests to node capacity, taints and PVC binding. |
| ImagePullBackOff | get-image-pull-errors, get-pod-events | Confirm image name, architecture, registry credentials and node reachability. |
| CrashLoopBackOff | get-previous-logs, get-termination-reasons | Find the first exception before restarting. Check configuration and probe timing. |
| OOMKilled | get-oom-killed-pods, get-pod-resource-usage | Compare memory limit, JVM heap and non-heap overhead. Current values can miss peaks. |
| Probe failure | get-pod-probes, describe-pod | Verify port 9090 and actuator path. Give slow startup its own threshold. |
| Service timeout | get-service-selectors, get-service-endpoints | Compare ready pod labels, targetPort, DNS and network policies. |
| 401 | check-oidc-discovery, check-jwks | Check exact issuer, time, token type and audience. Never paste live tokens into a website. |
| 403 | get-authorization-policies, get-workload-identity | Compare principal, method, role mapping and path. Inspect proxy versus Spring logs. |
| 404 | get-virtual-services, get-istio-routes | Verify host, gateway attachment, route order and controller path. |
| 502 or 503 | get-istio-endpoints, get-service-endpoints | Confirm upstream port, readiness and expected TLS protocol. |
| 504 | get-deployment-logs, get-istio-proxy-logs | Compare request duration with timeouts. Investigate the slow dependency first. |
| TLS failure | verify-certificate-san, get-certificate-expiration | Verify chain, DNS SAN, issuer and both peers’ trust stores. |
| Helm failed | get-helm-release-history, get-namespace-events | Check failed hooks, ownership and CRD availability. Do not blindly uninstall stateful services. |
| Missing metrics | get-prometheus-targets, get-service-monitors | Validate selector, named port, scrape path and mesh identity. |
| Queue stuck | describe-scaled-object, get-keda-logs | Check queue host, credentials, backlog, max replicas and external metrics API. |

## Collect a focused report

```bash
bash scripts/43-troubleshooting/diagnose-deployment.sh --namespace demo --deployment java-api-server --output json
bash scripts/07-pods/get-pods.sh --namespace demo
bash scripts/08-logs/get-previous-logs.sh --namespace demo --pod REPLACE_WITH_POD --container app --tail 100
```

Replace the pod name first. No previous instance is normal if the pod has never restarted. Reports list warning reasons and readiness. They cannot prove a root cause. Preserve evidence in a private folder, remove credentials and personal data before sharing, and rerun the original failing request after a change.
