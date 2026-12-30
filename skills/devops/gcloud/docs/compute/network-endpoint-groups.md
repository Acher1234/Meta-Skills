# `gcloud compute network-endpoint-groups`

Read and manipulate Compute Engine network endpoint groups. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine network endpoint group.

```bash
gcloud compute network-endpoint-groups create NAME
gcloud compute network-endpoint-groups create my-neg --zone=us-central1-a --network=my-network --subnet=my-subnetwork
```

- `--region`: Region of the network endpoint group to operate on. If not specified, you…
- `--zone`: Zone of the network endpoint group to operate on. If not specified and the…
- `--network`: Name of the network in which the NEG is created. For networkEndpointType…
- `--subnet`: Name of the subnet to which all network endpoints belong. If not specified,…

Flags: `--app-engine-app`, `--app-engine-service`, `--app-engine-url-mask`, `--app-engine-version`, `--cloud-function-name`, `--cloud-function-url-mask`, `--cloud-run-service`, `--cloud-run-tag`, `--cloud-run-url-mask`, `--default-port`, `--global`, `--network-endpoint-type`, `--producer-port`, `--psc-target-service`

### `delete`  ⚠️ write

Delete a Compute Engine network endpoint group.

```bash
gcloud compute network-endpoint-groups delete NAME
gcloud compute network-endpoint-groups delete my-neg --zone=us-central1-a
```

- `--region`: Region of the network endpoint group to operate on. If not specified, you…
- `--zone`: Zone of the network endpoint group to operate on. If not specified and the…

Flags: `--global`

### `describe`

Describe a Compute Engine network endpoint group.

```bash
gcloud compute network-endpoint-groups describe NAME
gcloud compute network-endpoint-groups describe my-neg --zone=us-central1-a
```

- `--region`: Region of the network endpoint group to operate on. If not specified, you…
- `--zone`: Zone of the network endpoint group to operate on. If not specified and the…

Flags: `--global`

### `list`

List Google Compute Engine network endpoint groups.

```bash
gcloud compute network-endpoint-groups list [NAME …]
gcloud compute network-endpoint-groups list
gcloud compute network-endpoint-groups list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--zones`

### `list-network-endpoints`

List network endpoints in a network endpoint group.

```bash
gcloud compute network-endpoint-groups list-network-endpoints NAME
gcloud compute network-endpoint-groups list-network-endpoints my-neg --zone=us-central1-a
```

- `--region`: Region of the network endpoint group to operate on. If not specified, you…
- `--zone`: Zone of the network endpoint group to operate on. If not specified and the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Compute Engine network endpoint group.

```bash
gcloud compute network-endpoint-groups update NAME (--add-endpoint \| --remove-endpoint)
gcloud compute network-endpoint-groups update my-neg --zone=us-central1-a --add-endpoint=instance=my-instance1,ip=127.0.0.1,port=1234 --add-endpoint=instance=my-instance2
gcloud compute network-endpoint-groups update my-neg --zone=us-central1-a --remove-endpoint=instance=my-instance1,ip=127.0.0.1,port=1234 --remove-endpoint=instance=my-instance2
```

- `--add-endpoint`: The network endpoint to add to the network endpoint group. Keys used depend on…
- `--remove-endpoint`: The network endpoint to detach from the network endpoint group. Keys used…
- `--region`: Region of the network endpoint group to operate on. If not specified, you…
- `--zone`: Zone of the network endpoint group to operate on. If not specified and the…

Flags: `--global`
