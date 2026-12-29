# 29-java-build

Use --help from this folder. Change commands below preview only.

## build-all-java-applications

Package all seven applications with Maven and JDK 25.

```
./build-all-java-applications.sh --dry-run
build-all-java-applications.bat --dry-run
```

## build-java-application

Build java application.

```
./build-java-application.sh --name sample --dry-run
build-java-application.bat --name sample --dry-run
```

## build-java-docker-image

Build java docker image.

```
./build-java-docker-image.sh --image nginx --name sample --tag 1.27.5 --dry-run
build-java-docker-image.bat --image nginx --name sample --tag 1.27.5 --dry-run
```

## clean-java-project

Clean java project.

```
./clean-java-project.sh --name sample --dry-run
clean-java-project.bat --name sample --dry-run
```

## compile-java-project

Compile java project.

```
./compile-java-project.sh --name sample --dry-run
compile-java-project.bat --name sample --dry-run
```

## load-java-image-kind

Load java image kind.

```
./load-java-image-kind.sh --cluster demo --image nginx --tag 1.27.5 --dry-run
load-java-image-kind.bat --cluster demo --image nginx --tag 1.27.5 --dry-run
```

## package-java-project

Package java project.

```
./package-java-project.sh --name sample --dry-run
package-java-project.bat --name sample --dry-run
```

## push-java-docker-image

Push java docker image.

```
./push-java-docker-image.sh --image nginx --tag 1.27.5 --dry-run
push-java-docker-image.bat --image nginx --tag 1.27.5 --dry-run
```

## run-java-application

Run java application.

```
./run-java-application.sh --name sample --dry-run
run-java-application.bat --name sample --dry-run
```

## test-java-project

Test java project.

```
./test-java-project.sh --name sample --dry-run
test-java-project.bat --name sample --dry-run
```
