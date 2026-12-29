# Version and evidence matrix · 28 December 2026

| Component | Version or target | Evidence |
|---|---|---|
| Java | OpenJDK 25.0.2 | Local compilation and TLS exercise |
| Spring Boot / Security | 3.5.16 / 6.5.11 | Local classpath tests |
| Maven | 3.9.11 | Wrapper configuration and dependency resolution attempted |
| Helm | 3.18.6 | Local lint and render |
| kubectl | 1.34.1 | Client only |
| Istio | 1.29.2 | Proposed chart pin, retrieval and compatibility unverified |
| KEDA | 2.21.2 | Chart index only |
| Keycloak | 26.4.7 | Proposed image, no deployment |
| PostgreSQL | 17.6 Alpine | Proposed image, no deployment |
| Kind, AKS, generic | Existing cluster | No live server |
| macOS / Windows | Bash / CMD and Python 3.10+ | No native host test |

Treat these as lab targets. Check availability and supported combinations before installing. Read the current release support notices. Registry tags can change. Rebuild and pin immutable digests before distributing images.

[Spring requirements](https://docs.spring.io/spring-boot/3.5/system-requirements.html) · [Kubernetes](https://kubernetes.io/docs/reference/kubectl/) · [Helm](https://helm.sh/docs/) · [Istio](https://istio.io/latest/docs/setup/install/helm/) · [KEDA](https://keda.sh/docs/) · [Keycloak](https://www.keycloak.org/server/containers) · [AKS](https://learn.microsoft.com/azure/aks/) · [Kind](https://kind.sigs.k8s.io/) · [Prometheus](https://prometheus.io/docs/)
