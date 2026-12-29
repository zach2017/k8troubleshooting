# 23-mtls

Use --help from this folder. Change commands below preview only.

## create-demo-ca

Generate an isolated lab CA, server and client certificates and Java stores in a new directory.

```
./create-demo-ca.sh --dry-run
create-demo-ca.bat --dry-run
```

## enable-mtls-permissive

Set namespace PeerAuthentication. Review all non-mesh callers before enforcement.

```
./enable-mtls-permissive.sh --context kind-demo --dry-run
enable-mtls-permissive.bat --context kind-demo --dry-run
```

## enable-mtls-strict

Set namespace PeerAuthentication. Review all non-mesh callers before enforcement.

```
./enable-mtls-strict.sh --context kind-demo --dry-run
enable-mtls-strict.bat --context kind-demo --dry-run
```

## get-certificate-expiration

Get certificate expiration.

```
./get-certificate-expiration.sh --cert example
get-certificate-expiration.bat --cert example
```

## get-destination-rule-tls

Get destination rule tls.

```
./get-destination-rule-tls.sh
get-destination-rule-tls.bat
```

## get-mtls-status

Get mtls status.

```
./get-mtls-status.sh
get-mtls-status.bat
```

## get-proxy-certificates

Get proxy certificates.

```
./get-proxy-certificates.sh --pod api-123
get-proxy-certificates.bat --pod api-123
```

## get-workload-identity

Get workload identity.

```
./get-workload-identity.sh --pod api-123
get-workload-identity.bat --pod api-123
```

## test-mtls-rejection

Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.

```
./test-mtls-rejection.sh
test-mtls-rejection.bat
```

## test-mtls-success

Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.

```
./test-mtls-success.sh
test-mtls-success.bat
```

## validate-certificate-chain

Validate certificate chain.

```
./validate-certificate-chain.sh --ca example --cert example
validate-certificate-chain.bat --ca example --cert example
```

## verify-certificate-expiration

Verify certificate expiration.

```
./verify-certificate-expiration.sh --cert example
verify-certificate-expiration.bat --cert example
```

## verify-certificate-san

Verify certificate san.

```
./verify-certificate-san.sh --cert example
verify-certificate-san.bat --cert example
```

## verify-mtls

Compare injected and non-injected curl pod requests to java-home. Check proxy telemetry separately.

```
./verify-mtls.sh
verify-mtls.bat
```
