# 47-airgap

Use --help from this folder. Change commands below preview only.

## export-image-archives

Export image archives.

```
./export-image-archives.sh --file resource.yaml --image nginx --tag 1.27.5 --dry-run
export-image-archives.bat --file resource.yaml --image nginx --tag 1.27.5 --dry-run
```

## import-image-archives

Import image archives.

```
./import-image-archives.sh --file resource.yaml --dry-run
import-image-archives.bat --file resource.yaml --dry-run
```

## list-required-charts

List Helm repositories and version arguments used by the installer.

```
./list-required-charts.sh
list-required-charts.bat
```

## list-required-images

List images referenced in local app builds and local charts. Resolve upstream charts separately.

```
./list-required-images.sh
list-required-images.bat
```

## mirror-container-images

Mirror container images.

```
./mirror-container-images.sh --image nginx --registry example --tag 1.27.5 --dry-run
mirror-container-images.bat --image nginx --registry example --tag 1.27.5 --dry-run
```

## mirror-helm-charts

Mirror helm charts.

```
./mirror-helm-charts.sh --file resource.yaml --registry example --dry-run
mirror-helm-charts.bat --file resource.yaml --registry example --dry-run
```
