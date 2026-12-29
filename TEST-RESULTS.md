# Verification record · 28 December 2026

| Check | Observed result |
|---|---|
| Bash syntax | 669 launchers passed bash -n |
| Windows launchers | 669 corresponding files and argument forwarding strings verified. Native execution not tested |
| Shared command parser | 669 help screens and 669 sample previews passed in-process |
| CLI tests | 11 passed, including simulated forbidden access, pod filtering, bad names, ports, confirmation and namespace guards |
| Helm | Eight custom charts linted and rendered locally. Seven Java values variants also rendered. No API server validation |
| Java | Seven application sources compiled with javac 25.0.2 using a separately assembled Maven Central classpath |
| Spring MockMvc | Three JUnit tests passed. Anonymous products request returned 401, viewer read succeeded and delete returned 403, admin status succeeded |
| Java TLS | Locally generated certificates. Server accepted CN=java-mtls-client. Curl with the trusted CA and no client certificate failed with TLS certificate required |
| Maven | Dependency downloads did not complete in the test window. No Maven package or Docker build certified |
| Kind bootstrap simulation | Completed with simulated Docker, Kind, Helm and kubectl and real temporary certificate generation. Checks call order and argument parsing only. |
| Live infrastructure | No Docker daemon or configured Kubernetes cluster. No AKS, Kind, Keycloak SSO, Istio, KEDA, PostgreSQL, dashboard or recovery integration run |

Run python3 tests/validate.py and python3 tests/test_cli.py from the extracted folder. Run bash ci/build.sh on a Java 25 Docker host. The included browser test requires Playwright, Chromium, trusted lab CA, hosts entries and a running lab. Command previews verify parsing only. Upstream manifests, service names and chart compatibility still require staging checks.
