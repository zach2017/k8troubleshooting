# Operator field guide

## What each layer does

A cluster resembles a grocery store with several work areas. Nodes supply room and electricity. Pods are workstations, a Deployment keeps the requested number staffed, and a Service gives customers one number to call. In school terms a namespace is a grade, the gateway is the front door and a JWT is a signed permission slip. These comparisons have limits. A namespace alone does not stop traffic, and possession of an ID does not grant permission to edit inventory.

```mermaid
flowchart TD
 Browser --> Gateway
 Gateway --> Home
 Gateway --> Keycloak
 Gateway --> Web
 Gateway --> Admin
 Keycloak --> PostgreSQL
 Web --> API
 ServiceClient --> API
 KEDA --> Workers
 Broker --> Workers
```

## Sign-in and service calls

```mermaid
sequenceDiagram
 participant B as Browser
 participant W as Web client
 participant K as Keycloak
 participant A as API
 B->>W: Open protected page
 W->>B: Redirect with PKCE challenge
 B->>K: Authenticate
 K->>B: Redirect with code
 B->>W: Return code
 W->>K: Code and verifier
 K->>W: ID and access tokens
 W->>A: Access token over the mesh
 A->>W: Products or refusal
 W->>B: Response
 B->>W: Confirm logout
 W->>B: End local session and redirect
 B->>K: End SSO session
```

The home site is public. The browser pages use Spring Security. The API checks issuer, signature, expiry, audience and a flat roles claim. The service client refreshes its token before expiry and calls the products endpoint each minute. API data is in memory. Changes are local to each replica and disappear on restart. Use one replica to practice edits. Viewer reads products, user reads inventory, developer adds or edits and admin can delete. Test accounts include their group roles. Signing out does not immediately revoke already issued JWTs or every other application's local session.

The issuer must be exactly https://keycloak.demo.local:8443/realms/demorealm for the bundled site. The gateway terminates app HTTPS and passes Keycloak TLS through. An internal host alias points Java to the Keycloak Service IP. It avoids a second issuer URL. In real environments use trusted certificates and split DNS. Check Keycloak discovery first. A Keycloak 400 often means the scheme, hostname, port or callback differs from the registered URL. Never solve this by permitting all redirects.

## Build and deploy one application

```bash
bash scripts/29-java-build/build-java-application.sh --name java-home
bash scripts/29-java-build/build-java-docker-image.sh --name java-home --image java-home --tag 1.0.0
bash scripts/29-java-build/load-java-image-kind.sh --cluster demo --image java-home --tag 1.0.0
bash scripts/30-java-deploy/deploy-java-home.sh --context kind-demo --namespace sandbox --image java-home --tag 1.0.0
```

Maven builds target/app.jar. The Dockerfile compiles independently, then copies the jar to a non-root runtime. The Kind loader transfers the image to existing nodes. Use a new tag for each replacement. In AKS use build-acr-image with --directory applications/java-home --file Dockerfile and use the fully qualified registry image in the final command. Check the Dockerfile path relative to the ACR context. Registry builds incur charges. For a private registry, supply imagePullSecrets in a values file. The optional Kind registry utility connects a Docker network only. Containerd still needs an appropriate registry mirror. Direct loading is simpler in Kind.

## Manual installation map

1. Check namespace ownership, helm list -A, storage classes, node capacity and existing controllers. Create only missing lab namespaces. The lab uses database, identity, demo, scaling, istio-system, istio-ingress and keda.
2. Install istio-base before istiod, then istio-gateway. Inspect the actual gateway labels and service account. Routing assumes istio=ingress. Adapt the selector if the release name or revision differs. Only enable injection on demo, before deploying clients. Restarting an existing workload to add a sidecar can cause downtime.
3. Run create-demo-ca in a private working directory. The certificate generator makes a 30-day CA, 14-day leaves, key stores and trust store. Use lib/demo.py as the exact list of Secret names and keys. Example prerequisites include db-login in database and identity, kc-admin, keycloak-tls and realm-login in identity, market-tls in istio-ingress and one TLS Secret per app. Never distribute the CA key.
4. Install PostgreSQL, then Keycloak. To use an external database, skip PostgreSQL and override jdbc and user. Supply db-login with the existing password. Inspect the readiness endpoint on port 9000 internally. Install keycloak-realm after readiness. The Helm post-install job reconciles named groups, users, clients and claims. A successful hook is removed. Review failed jobs before repeating the upgrade. For standalone admin commands set KC_URL to a trusted HTTPS origin and KC_CONFIG to a private directory containing admin-password and ca.crt.
5. Deploy the API before its callers and the TLS server before its client. The web and service clients need a Secret named APP-oidc with key secret. The lab host.json passes the Service IP to the chart. Install routing before testing browser URLs. Keep the gateway port forward open.
6. Apply istio-security to demo only after checking sidecars. It uses STRICT mTLS and an allowlist for the API port. Spring always validates API JWTs. For additional Envoy validation, place public realm keys in a values file under jwks with a keys array and upgrade istio-security. Refresh the public keys after rotation. Without jwks, there is no Envoy token validation. This sample does not configure central browser authentication.
7. Install KEDA once. Inspect scaled objects and HPA before adding a trigger. Do not attach a second HPA to a KEDA-controlled target.

## Prove the security boundaries

Run deploy-mesh-test-pod and deploy-nonmesh-test-pod from scripts/11-networking against demo. Wait for both pods to become Ready. Run scripts/23-mtls/verify-mtls.sh with --namespace demo and the exact context. Both checks should show true. The non-mesh test looks for a connection reset. A rejection alone cannot distinguish encryption from network failure. Check the destination reporter's connection_security_policy, the proxy certificates and the policies. Delete the marked test pods when done.

Java mTLS is an independent handshake. The server checks a trusted client certificate and its subject. Look for Peer accepted CN=java-mtls-client in client logs. When mesh encryption and Java TLS are both active, proxies see encrypted application bytes and cannot inspect the inner HTTP path. Use JWT checks in the application or terminate application TLS at a trusted policy enforcement point.

## Two scaling labs

The built-in cron example requests two replicas for the first four minutes of each ten-minute UTC interval. After the active window expect cooldown and possible HPA stabilization delays before zero. For event-driven scaling run the following after KEDA and the scaling namespace exist.

```bash
bash scripts/32-keda/create-queue-credentials.sh --context kind-demo
bash scripts/32-keda/install-queue-lab.sh --context kind-demo
bash scripts/32-keda/watch-keda-scaling.sh --context kind-demo --namespace scaling
kubectl --context kind-demo -n scaling get deploy,hpa,scaledobject -w
```

The producer declares an orders queue and sends 60 small messages. Workers take one message every three seconds. The target is 12 queued messages per replica, with at most five workers. KEDA polls every 15 seconds and waits 60 seconds before returning to zero. The lab uses unencrypted isolated broker traffic and test data. If nothing scales, check send-orders logs, broker readiness, the orders TriggerAuthentication reference and KEDA operator events. CPU alone provides no new demand signal while no worker exists. Run uninstall-queue-lab to discard the queue. Remove queue-login only if it belongs to this lab.

## Recover and clean up

Back up a reviewed deployment with backup-deployment --name java-home --namespace demo --output-file home.json. Inspect the file and use restore-deployment --namespace recovery --file home.json --context YOUR-CONTEXT --dry-run. Check labels and dependencies first. This will not transfer Services, credentials, storage contents or Helm ownership. For Helm releases prefer reinstalling the same chart and values. The PostgreSQL backup script creates a custom dump and a sidecar JSON digest. Store both on encrypted media. Restore only into a fresh empty database with compatible PostgreSQL tools. Rehearse before depending on it.

Stop traffic and remove test workloads. Uninstall the queue lab, scaling example, security, routes and application releases. Remove realm jobs, Keycloak and PostgreSQL only after backing up state. Uninstall KEDA and gateway, then istiod and base only when exclusively owned and no users remain. PVCs and CRDs can remain. Inspect them individually. Never remove shared namespaces. Undo the local hosts entries and browser trust. Protect or remove the private lab directory.
