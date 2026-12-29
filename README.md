# Kubernetes platform toolkit · lab edition

**Troubleshooting commands** · [Open the searchable field guide](docs/Kubernetes-Troubleshooting-Commands.html) or [read the Markdown version](docs/Kubernetes-Troubleshooting-Commands.md). Use the section menu or browser search to find a symptom.

Start with [QUICKSTART.md](QUICKSTART.md), [the searchable command index](SCRIPT-INDEX.html), [validation results](TEST-RESULTS.md) and [scope](IMPLEMENTATION-STATUS.md). This is a partial implementation of the full platform specification. Use an isolated lab.

669 individual tasks each have a Bash and a Windows CMD launcher. Keep the extracted tree together. Each launcher forwards arguments to lib/cli.py using Python 3.10+ standard library. There is no WSL dependency. All commands in this guide start at the repository root. In Windows use backslashes and replace .sh with .bat.

## Where to look

| Need | Start here |
|---|---|
| Understand the cluster | scripts/02-cluster, 03-contexts, 05-nodes |
| Fix a failed deployment | scripts/06-deployments through 11-networking, 43-troubleshooting |
| Inspect AKS or ACR | scripts/19-azure-aks |
| Route encrypted traffic | scripts/20-istio through 23-mtls |
| Configure identity | helm/keycloak, helm/keycloak-realm, scripts/24-keycloak and 25-keycloak-realms |
| Build or deploy Spring services | applications, scripts/29-java-build and 30-java-deploy |
| Observe scaling | helm/queue-lab, scripts/32-keda and 33-autoscaling |
| Make an incident report | scripts/44-reporting |
| Validate a checkout | python3 tests/validate.py |

## Command behavior

Read operations use the current kubeconfig context unless overridden. Always specify --context on shared computers. Change operations using the cluster require a selected context, and confirmation or --yes. Inspect --dry-run before using --yes. Previews show the intended command or handler. They do not validate it against a server or enumerate orchestrator substeps. --timeout bounds captured commands, in seconds. Interactive watches, Maven builds, log follows and port forwards run until completion or interruption.

Each task accepts --help and -h. CMD also supports /?. Most commands call native tools. In the operation line of help, k means kubectl, h means helm, i means istioctl, and @ denotes a Python handler. Use --verbose to view actual commands. Required tools must be installed on PATH. Python is needed for the normal help renderer.

Profiles live under config. Copy kind.env.example to kind.env and edit only the values you need. Profiles are parsed as literal KEY=value lines. No shell execution or quote stripping. Set TOOLKIT_PROFILE=kind, TOOLKIT_CONTEXT=kind-demo or pass --profile kind --context kind-demo. Explicit arguments win over TOOLKIT_ environment settings, profile values and defaults. Avoid overriding NAMESPACE globally. Component commands select their own namespace. The demo expects default names.

Native get commands support --output json and yaml where applicable. Text commands may be wrapped in JSON. CSV is line-oriented. HTML is escaped preformatted output. --output-file creates a new file and refuses overwrites. Use a protected folder. The report command returns 15 when resources appear unhealthy and 19 for partial access. Missing CRDs, absent add-ons and denied access require investigation. A successful native command can still show an unhealthy resource.

| Exit | Meaning |
|---|---|
|0, 1, 2|Success, external command failure, invalid arguments|
|3, 4, 5, 6|Tool missing, unreachable, forbidden, missing resource|
|7, 8, 10, 12|Timeout, input or file validation, authentication, TLS|
|15, 16, 17, 18, 19|Health issue, unsupported, conflict, cancelled, incomplete|

## Source and regeneration

Edit tools/catalog.py for operation definitions. Run python3 tools/catalog.py then python3 tools/generate.py to refresh metadata, launcher pairs and HTML/CSV/Markdown/JSON indexes. Delete stale launchers if moving or renaming tasks. Do not hand-edit generated launchers. Run python3 tests/validate.py. Additional build agents need Java 25, Maven, Helm 3, Docker, Git and Python. Review ci/ and .github/workflows. CI examples build locally and do not publish or deploy.

## Safety

Review [SECURITY.md](SECURITY.md) before making changes. Generated data, backups, role assignments, public endpoints and load tests remain your responsibility. No script creates a Kubernetes cluster. Do not run full lab automation against an existing shared environment.
# k8troubleshooting
