# 05-nodes

Use --help from this folder. Change commands below preview only.

## cordon-node

Cordon node.

```
./cordon-node.sh --context kind-demo --node demo-worker --dry-run
cordon-node.bat --context kind-demo --node demo-worker --dry-run
```

## describe-node

Describe node.

```
./describe-node.sh --node demo-worker
describe-node.bat --node demo-worker
```

## drain-node

Evict workloads while respecting disruption budgets. Check spare capacity first.

```
./drain-node.sh --context kind-demo --node demo-worker --timeout 300 --dry-run
drain-node.bat --context kind-demo --node demo-worker --timeout 300 --dry-run
```

## get-node-capacity

Get node capacity.

```
./get-node-capacity.sh --node demo-worker
get-node-capacity.bat --node demo-worker
```

## get-node-conditions

Get node conditions.

```
./get-node-conditions.sh --node demo-worker
get-node-conditions.bat --node demo-worker
```

## get-node-details

Get node details.

```
./get-node-details.sh --node demo-worker
get-node-details.bat --node demo-worker
```

## get-node-events

Get node events.

```
./get-node-events.sh --node demo-worker
get-node-events.bat --node demo-worker
```

## get-node-labels

Get node labels.

```
./get-node-labels.sh --node demo-worker
get-node-labels.bat --node demo-worker
```

## get-node-pods

Get node pods.

```
./get-node-pods.sh --node demo-worker
get-node-pods.bat --node demo-worker
```

## get-node-status

Get node status.

```
./get-node-status.sh --node demo-worker
get-node-status.bat --node demo-worker
```

## get-node-taints

Get node taints.

```
./get-node-taints.sh --node demo-worker
get-node-taints.bat --node demo-worker
```

## get-node-usage

Get node usage.

```
./get-node-usage.sh --node demo-worker
get-node-usage.bat --node demo-worker
```

## get-nodes

Get nodes.

```
./get-nodes.sh
get-nodes.bat
```

## label-node

Label node.

```
./label-node.sh --context kind-demo --label team=lab --node demo-worker --dry-run
label-node.bat --context kind-demo --label team=lab --node demo-worker --dry-run
```

## remove-node-label

Remove node label.

```
./remove-node-label.sh --context kind-demo --key example --node demo-worker --dry-run
remove-node-label.bat --context kind-demo --key example --node demo-worker --dry-run
```

## remove-node-taint

Remove node taint.

```
./remove-node-taint.sh --context kind-demo --key example --node demo-worker --dry-run
remove-node-taint.bat --context kind-demo --key example --node demo-worker --dry-run
```

## taint-node

Taint node.

```
./taint-node.sh --context kind-demo --node demo-worker --taint example --dry-run
taint-node.bat --context kind-demo --node demo-worker --taint example --dry-run
```

## uncordon-node

Uncordon node.

```
./uncordon-node.sh --context kind-demo --node demo-worker --dry-run
uncordon-node.bat --context kind-demo --node demo-worker --dry-run
```

## watch-nodes

Watch nodes.

```
./watch-nodes.sh
watch-nodes.bat
```
