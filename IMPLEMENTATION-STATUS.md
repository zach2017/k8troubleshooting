# Scope and remaining work

This is a lab edition. SCRIPT-INDEX.json is the exact inventory. TEST-RESULTS.md describes the evidence. All launchers share a Python runtime. There are no WSL or PowerShell requirements. A pair counts as one task.

Included are cluster and application inspection, logs, deployment and service changes, Azure CLI wrappers, Helm controls, local charts, seven Java projects, realm reconciliation, a Kind bootstrap, TLS certificates, two scaling examples, a dashboard, a PromQL reference, logical PostgreSQL and selected manifest backup tools and CI examples.

Still open relative to the full specification

- Live compatibility checks, native Windows and macOS runs, full Maven and Docker builds, end-to-end SSO, scaling and recovery tests. No production readiness claim.
- Automated full installation targets a fresh Kind lab only. Existing AKS, Docker Desktop, on-premises and generic clusters use individual commands. Automatic resume, resource inventory cleanup, centralized OAuth2 Proxy enforcement, ambient mesh and comprehensive GitOps automation remain open.
- Partial command coverage. The named catalog does not contain every requested alias, management operation, role, diagnostic, trigger, addon, Azure integration or flag. Report handlers collect evidence rather than performing full automatic diagnosis. Some tasks use file-driven kubectl or Helm commands. Users must review their inputs. The CLI requires Python, even for normal help.
- No complete offline dependency bundle, secret vault integration, encrypted whole-namespace snapshot, general volume restore, unified support bundle or automated certificate rotation. Airgap helpers cover image and chart handling only.
- The guides consolidate the requested documents and exercises. Additional individual playbooks, dashboards, named labs, load scenarios, native platform tests, all negative identity tests and exhaustive per-command examples remain open. The Java UI and example data are intentionally small. Service calls lack full retry and telemetry configuration.
