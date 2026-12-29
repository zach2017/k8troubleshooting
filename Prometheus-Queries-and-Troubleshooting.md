# Prometheus queries and troubleshooting

Open the Prometheus expression browser, or forward the prometheus-operated Service in monitoring to port 9090 and pass an expression to query-prometheus --query. Adjust the URL with --prometheus. Start with up, then use get-prometheus-targets to see scrape failures. Missing series mean unknown coverage. Check labels and scrape interval before treating zero as evidence. These queries are examples for local verification.

## Failed scrapes

Source · Prometheus

```promql
up == 0
```

Any row means a configured target failed its last scrape. Check the target error.

## Unavailable nodes

Source · kube-state-metrics

```promql
kube_node_status_condition{condition="Ready",status="true"} == 0
```

Inspect node conditions and lease updates.

## CPU busy percent

Source · node-exporter

```promql
100 * (1 - avg by(instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])))
```

Compare sustained usage to workload latency.

## Memory used percent

Source · node-exporter

```promql
100*(1-node_memory_MemAvailable_bytes/node_memory_MemTotal_bytes)
```

Look for rising usage and node pressure.

## Pod CPU cores

Source · kubelet cAdvisor

```promql
sum by(namespace,pod) (rate(container_cpu_usage_seconds_total{container!="",container!="POD"}[5m]))
```

Compare cores to CPU requests and limits.

## Pod memory bytes

Source · kubelet cAdvisor

```promql
sum by(namespace,pod) (container_memory_working_set_bytes{container!="",container!="POD"})
```

Check growth before a restart.

## CPU throttling

Source · kubelet cAdvisor

```promql
sum by(pod) (rate(container_cpu_cfs_throttled_seconds_total[5m]))
```

Check CPU limits and response time.

## Recent restarts

Source · kube-state-metrics

```promql
sum by(namespace,pod) (increase(kube_pod_container_status_restarts_total[15m]))
```

Read previous container logs for pods with increases.

## Crash loops

Source · kube-state-metrics

```promql
kube_pod_container_status_waiting_reason{reason="CrashLoopBackOff"} == 1
```

Inspect exit reasons and startup probes.

## Pod backlog

Source · kube-state-metrics

```promql
kube_pod_status_phase{phase=~"Pending|Failed"} == 1
```

Read scheduler events and PVC conditions.

## Unavailable deployments

Source · kube-state-metrics

```promql
kube_deployment_status_replicas_unavailable > 0
```

Check whether the rollout is progressing.

## PVC free percent

Source · kubelet

```promql
100*kubelet_volume_stats_available_bytes/kubelet_volume_stats_capacity_bytes
```

Check volume support, usage trends and expansion.

## Traffic by HTTP code

Source · Istio destination proxy

```promql
sum by(destination_service,response_code) (rate(istio_requests_total{reporter="destination"}[5m]))
```

Separate errors by destination and status.

## Mesh transport

Source · Istio destination proxy

```promql
sum by(connection_security_policy,destination_service) (rate(istio_requests_total{reporter="destination"}[5m]))
```

Generate requests and look for mutual_tls for the exact destination.

## HTTP server failures

Source · Istio proxy

```promql
sum by(destination_service) (rate(istio_requests_total{reporter="destination",response_code=~"5.."}[5m]))
```

Compare to total requests. Check endpoint readiness.

## Latency p95 milliseconds

Source · Istio histogram

```promql
histogram_quantile(0.95,sum by(le,destination_service) (rate(istio_request_duration_milliseconds_bucket{reporter="destination"}[5m])))
```

Check slow services and trace representative requests.

## JVM heap bytes

Source · Micrometer

```promql
sum by(instance) (jvm_memory_used_bytes{area="heap"})
```

Watch whether the baseline grows after collections.

## GC pause seconds per second

Source · Micrometer

```promql
rate(jvm_gc_pause_seconds_sum[5m])
```

Compare spikes to latency.

## Spring request volume

Source · Micrometer

```promql
sum by(uri,status) (rate(http_server_requests_seconds_count[5m]))
```

Check templates and avoid high-cardinality paths.

## Keycloak series inventory

Source · Keycloak management metrics

```promql
count by(__name__) ({__name__=~"keycloak_.+"})
```

Enable metrics and scrape the management port before choosing event labels.

## KEDA failures

Source · KEDA operator

```promql
increase(keda_scaler_errors_total[15m])
```

Inspect scaler logs and authentication references.

## HPA target

Source · kube-state-metrics

```promql
kube_horizontalpodautoscaler_status_desired_replicas
```

Compare desired and current counts with the maximum.

## PostgreSQL availability

Source · postgres_exporter

```promql
pg_up
```

A zero indicates a failed database connection. This exporter is separate.

## Certificate days remaining

Source · cert-manager

```promql
(certmanager_certificate_expiration_timestamp_seconds-time())/86400
```

Check renewal errors for expiring managed certificates. Local lab leaves are outside cert-manager.

