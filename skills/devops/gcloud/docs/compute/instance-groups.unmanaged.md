# `gcloud compute instance-groups unmanaged`

Read and manipulate Compute Engine unmanaged instance group. Back to [index](index.md).

### `add-instances`  ⚠️ write

Adds instances to an unmanaged instance group by name.

```bash
gcloud compute instance-groups unmanaged add-instances NAME --instances
```

- `--instances`: A list of names of instances to add to the instance group. These must exist…
- `--zone`: Zone of the instance group to operate on. If not specified and the…

### `create`  ⚠️ write

Create a Compute Engine unmanaged instance group.

```bash
gcloud compute instance-groups unmanaged create NAME
```

- `--zone`: Zone of the instance group to create. If not specified and the `compute/zone`…

Flags: `--description`

### `delete`  ⚠️ write

Delete Compute Engine unmanaged instance groups.

```bash
gcloud compute instance-groups unmanaged delete NAME …
```

- `--zone`: Zone of the instance groups to delete. If not specified and the `compute/zone`…

### `describe`

Describe an instance group.

```bash
gcloud compute instance-groups unmanaged describe NAME
```

- `--zone`: Zone of the instance group to describe. If not specified and the…

### `get-named-ports`

Lists the named ports for an instance group resource.

```bash
gcloud compute instance-groups unmanaged get-named-ports NAME
gcloud compute instance-groups unmanaged get-named-ports example-instance-group --zone=us-central1-a
```

- `--zone`: Zone of the instance group to operate on. If not specified and the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Google Compute Engine unmanaged instance groups.

```bash
gcloud compute instance-groups unmanaged list [NAME …]
gcloud compute instance-groups unmanaged list
gcloud compute instance-groups unmanaged list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--zones`

### `list-instances`

List instances present in the instance group.

```bash
gcloud compute instance-groups unmanaged list-instances NAME
```

- `--zone`: Zone of the instance group to operate on. If not specified and the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `remove-instances`  ⚠️ write

Removes resources from an unmanaged instance group by instance name.

```bash
gcloud compute instance-groups unmanaged remove-instances NAME --instances
```

- `--instances`: The names of the instances to remove from the instance group.
- `--zone`: Zone of the instance group to operate on. If not specified and the…

### `set-named-ports`  ⚠️ write

Sets the list of named ports for an instance group.

```bash
gcloud compute instance-groups unmanaged set-named-ports NAME --named-ports
gcloud compute instance-groups unmanaged set-named-ports example-instance-group --named-ports=example-service:1111 --zone=us-central1-a
gcloud compute instance-groups unmanaged set-named-ports example-instance-group --named-ports="" --zone=us-central1-a
```

- `--named-ports`: The comma-separated list of key:value pairs representing the service name and…
- `--zone`: Zone of the instance group to operate on. If not specified and the…
