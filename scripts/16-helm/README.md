# 16-helm

Use --help from this folder. Change commands below preview only.

## add-helm-repository

Add helm repository.

```
./add-helm-repository.sh --name sample --url https://example.org --dry-run
add-helm-repository.bat --name sample --url https://example.org --dry-run
```

## download-helm-chart

Download helm chart.

```
./download-helm-chart.sh --chart ./helm/java-application --chart-version example --dry-run
download-helm-chart.bat --chart ./helm/java-application --chart-version example --dry-run
```

## get-helm-chart-versions

Get helm chart versions.

```
./get-helm-chart-versions.sh --chart ./helm/java-application
get-helm-chart-versions.bat --chart ./helm/java-application
```

## get-helm-default-values

Get helm default values.

```
./get-helm-default-values.sh --chart ./helm/java-application
get-helm-default-values.bat --chart ./helm/java-application
```

## get-helm-release-history

Get helm release history.

```
./get-helm-release-history.sh --release example
get-helm-release-history.bat --release example
```

## get-helm-release-status

Get helm release status.

```
./get-helm-release-status.sh --release example
get-helm-release-status.bat --release example
```

## get-helm-version

Get helm version.

```
./get-helm-version.sh
get-helm-version.bat
```

## install-helm-chart

Install helm chart.

```
./install-helm-chart.sh --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
install-helm-chart.bat --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
```

## lint-helm-chart

Lint helm chart.

```
./lint-helm-chart.sh --chart ./helm/java-application
lint-helm-chart.bat --chart ./helm/java-application
```

## list-helm-releases

List helm releases.

```
./list-helm-releases.sh
list-helm-releases.bat
```

## list-helm-repositories

List helm repositories.

```
./list-helm-repositories.sh
list-helm-repositories.bat
```

## package-helm-chart

Package helm chart.

```
./package-helm-chart.sh --chart ./helm/java-application --dry-run
package-helm-chart.bat --chart ./helm/java-application --dry-run
```

## remove-helm-repository

Remove helm repository.

```
./remove-helm-repository.sh --name sample --dry-run
remove-helm-repository.bat --name sample --dry-run
```

## rollback-helm-release

Rollback helm release.

```
./rollback-helm-release.sh --context kind-demo --release example --revision 1 --dry-run
rollback-helm-release.bat --context kind-demo --release example --revision 1 --dry-run
```

## search-helm-chart

Search helm chart.

```
./search-helm-chart.sh --chart ./helm/java-application
search-helm-chart.bat --chart ./helm/java-application
```

## template-helm-chart

Template helm chart.

```
./template-helm-chart.sh --chart ./helm/java-application --release example --values values.yaml
template-helm-chart.bat --chart ./helm/java-application --release example --values values.yaml
```

## test-helm-release

Test helm release.

```
./test-helm-release.sh --context kind-demo --release example --dry-run
test-helm-release.bat --context kind-demo --release example --dry-run
```

## uninstall-helm-release

Uninstall helm release.

```
./uninstall-helm-release.sh --context kind-demo --release example --dry-run
uninstall-helm-release.bat --context kind-demo --release example --dry-run
```

## update-helm-repositories

Update helm repositories.

```
./update-helm-repositories.sh --dry-run
update-helm-repositories.bat --dry-run
```

## upgrade-helm-chart

Upgrade helm chart.

```
./upgrade-helm-chart.sh --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
upgrade-helm-chart.bat --context kind-demo --chart ./helm/java-application --chart-version example --release example --values values.yaml --dry-run
```
