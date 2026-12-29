# 08-logs

Use --help from this folder. Change commands below preview only.

## export-logs

Export logs.

```
./export-logs.sh --pod api-123
export-logs.bat --pod api-123
```

## follow-logs

Follow logs.

```
./follow-logs.sh --pod api-123
follow-logs.bat --pod api-123
```

## get-application-errors

Get application errors.

```
./get-application-errors.sh --pod api-123
get-application-errors.bat --pod api-123
```

## get-container-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-container-logs.sh --container example --pod api-123
get-container-logs.bat --container example --pod api-123
```

## get-deployment-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-deployment-logs.sh --deployment java-api-server
get-deployment-logs.bat --deployment java-api-server
```

## get-ingress-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-ingress-logs.sh
get-ingress-logs.bat
```

## get-init-container-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-init-container-logs.sh --container example --pod api-123
get-init-container-logs.bat --container example --pod api-123
```

## get-istio-proxy-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-istio-proxy-logs.sh --pod api-123
get-istio-proxy-logs.bat --pod api-123
```

## get-java-application-errors

Get application errors.

```
./get-java-application-errors.sh --pod api-123
get-java-application-errors.bat --pod api-123
```

## get-java-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-java-logs.sh --deployment java-api-server
get-java-logs.bat --deployment java-api-server
```

## get-namespace-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-namespace-logs.sh --selector app=api
get-namespace-logs.bat --selector app=api
```

## get-pod-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-pod-logs.sh --pod api-123
get-pod-logs.bat --pod api-123
```

## get-previous-logs

Read container output. Use --since 30m to limit history. Logs may contain private data.

```
./get-previous-logs.sh --pod api-123
get-previous-logs.bat --pod api-123
```

## get-recent-errors

Get recent errors.

```
./get-recent-errors.sh --pod api-123
get-recent-errors.bat --pod api-123
```

## search-logs

Search logs.

```
./search-logs.sh --pod api-123
search-logs.bat --pod api-123
```
