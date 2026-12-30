# `gcloud source-manager hooks`

Manage Secure Source Manager hooks. Back to [index](index.md).

### `create`  ⚠️ write

Create a Secure Source Manager hook.

```bash
gcloud source-manager hooks create HOOK --target-uri
gcloud source-manager hooks create my-hook --repository=my-repo --region=us-central1 --target-uri=https://example.com/webhook --events=PUSH,PULL_REQUEST
```

- `--target-uri`: The target URI to which the payloads will be delivered.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…
- `--events`: The events that trigger hook on. Can be PUSH, PULL_REQUEST, or…

Flags: `--async`, `--disabled`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete a Secure Source Manager hook.

```bash
gcloud source-manager hooks delete HOOK
gcloud source-manager hooks delete my-hook --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager hook.

```bash
gcloud source-manager hooks describe HOOK
gcloud source-manager hooks describe my-hook --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager hooks under a repository.

```bash
gcloud source-manager hooks list --repository
gcloud source-manager hooks list --repository=my-repo --region=us-central1
```

- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Secure Source Manager hook.

```bash
gcloud source-manager hooks update HOOK
gcloud source-manager hooks update my-hook --repository=my-repo --region=us-central1 --disabled
gcloud source-manager hooks update my-hook --repository=my-repo --region=us-central1 --no-disabled
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…
- `--disabled`: Determines if the hook is disabled. Use `--disabled` to disable and…

Flags: `--async`, `--endpoint-mode`, `--events`, `--target-uri`
