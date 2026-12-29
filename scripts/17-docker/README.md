# 17-docker

Use --help from this folder. Change commands below preview only.

## build-docker-image

Build docker image.

```
./build-docker-image.sh --directory . --file resource.yaml --image nginx --tag 1.27.5 --dry-run
build-docker-image.bat --directory . --file resource.yaml --image nginx --tag 1.27.5 --dry-run
```

## build-multiarch-image

Build multiarch image.

```
./build-multiarch-image.sh --directory . --image nginx --tag 1.27.5 --dry-run
build-multiarch-image.bat --directory . --image nginx --tag 1.27.5 --dry-run
```

## get-docker-containers

Get docker containers.

```
./get-docker-containers.sh
get-docker-containers.bat
```

## get-docker-disk-usage

Get docker disk usage.

```
./get-docker-disk-usage.sh
get-docker-disk-usage.bat
```

## get-docker-images

Get docker images.

```
./get-docker-images.sh
get-docker-images.bat
```

## get-docker-networks

Get docker networks.

```
./get-docker-networks.sh
get-docker-networks.bat
```

## get-docker-status

Get docker status.

```
./get-docker-status.sh
get-docker-status.bat
```

## get-docker-version

Get docker version.

```
./get-docker-version.sh
get-docker-version.bat
```

## get-image-digest

Get image digest.

```
./get-image-digest.sh --image nginx --tag 1.27.5
get-image-digest.bat --image nginx --tag 1.27.5
```

## inspect-docker-image

Inspect docker image.

```
./inspect-docker-image.sh --image nginx --tag 1.27.5
inspect-docker-image.bat --image nginx --tag 1.27.5
```

## load-docker-image

Load docker image.

```
./load-docker-image.sh --file resource.yaml --dry-run
load-docker-image.bat --file resource.yaml --dry-run
```

## pull-docker-image

Pull docker image.

```
./pull-docker-image.sh --image nginx --tag 1.27.5 --dry-run
pull-docker-image.bat --image nginx --tag 1.27.5 --dry-run
```

## push-docker-image

Push docker image.

```
./push-docker-image.sh --image nginx --tag 1.27.5 --dry-run
push-docker-image.bat --image nginx --tag 1.27.5 --dry-run
```

## save-docker-image

Save docker image.

```
./save-docker-image.sh --file resource.yaml --image nginx --tag 1.27.5 --dry-run
save-docker-image.bat --file resource.yaml --image nginx --tag 1.27.5 --dry-run
```

## tag-docker-image

Tag docker image.

```
./tag-docker-image.sh --image nginx --registry example --tag 1.27.5 --dry-run
tag-docker-image.bat --image nginx --registry example --tag 1.27.5 --dry-run
```
