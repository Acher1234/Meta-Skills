# `gcloud compute instance-groups managed resize-requests`

List, create, delete, cancel, and describe ResizeRequests. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Compute Engine managed instance group resize request.

```bash
gcloud compute instance-groups managed resize-requests cancel NAME --resize-requests
gcloud compute instance-groups managed resize-requests cancel my-mig --resize-requests=resize-request-1
```

- `--resize-requests`: A list of comma-separated names of resize requests to cancel.
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

### `create`  ⚠️ write

Create a Compute Engine managed instance group resize request.

```bash
gcloud compute instance-groups managed resize-requests create NAME (--instances \| --resize-by) --resize-request
gcloud compute instance-groups managed resize-requests create my-mig --resize-request=resize-request-1 --resize-by=1 --requested-run-duration=3d1h30s
```

- `--instances`: A comma-separated list of instance names. The number of names you provide…
- `--resize-request`: The name of the resize request to create.
- `--resize-by`: The number of instances to create with this resize request. Instances have…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--requested-run-duration`

### `delete`  ⚠️ write

Delete a Compute Engine managed instance group resize request.

```bash
gcloud compute instance-groups managed resize-requests delete NAME --resize-requests
gcloud compute instance-groups managed resize-requests delete my-mig --resize-requests=resize-request-1
```

- `--resize-requests`: A list of comma-separated names of resize requests to delete.
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

### `describe`

Describe a Compute Engine managed instance group resize request resource.

```bash
gcloud compute instance-groups managed resize-requests describe NAME --resize-request
gcloud compute instance-groups managed resize-requests describe my-mig --resize-request=resize-request-1
```

- `--resize-request`: The name of the resize request to describe.
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

### `list`

List Compute Engine managed instance group resize requests.

```bash
gcloud compute instance-groups managed resize-requests list NAME
gcloud compute instance-groups managed resize-requests list example-managed-instance-group --zone=us-central1-a
gcloud compute instance-groups managed resize-requests list example-managed-instance-group --zone=us-central1-a --uri
```

- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…
- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
