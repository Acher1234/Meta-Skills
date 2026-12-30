# `gcloud anthos config controller`

Manage Anthos Config Controller instances. Back to [index](index.md).

### `create`  ⚠️ write

Create Anthos Config Controller instances.

```bash
gcloud anthos config controller create NAME
gcloud anthos config controller create acc-default --location=us-central1
```

- `--location`: The name of the Config Controller instance location. Currently, only…

Flags: `--async`, `--cluster-ipv4-cidr-block`, `--cluster-named-range`, `--full-management`, `--man-block`, `--man-blocks`, `--master-ipv4-cidr-block`, `--network`, `--services-ipv4-cidr-block`, `--services-named-range`, `--subnet`, `--use-private-endpoint`

### `delete`  ⚠️ write

Delete Anthos Config Controller instances.

```bash
gcloud anthos config controller delete NAME
gcloud anthos config controller delete NAME --location=LOCATION
```

- `--location`: The name of the Anthos Config Controller instance location. Currently, only…

Flags: `--async`

### `describe`

Describe Anthos Config Controller instances.

```bash
gcloud anthos config controller describe NAME
gcloud anthos config controller describe default --location=us-central1
```

- `--location`: The name of the Anthos Config Controller instance location. Currently, only…

### `get-config-connector-identity`

Fetch default Config Connector identity.

```bash
gcloud anthos config controller get-config-connector-identity NAME --location
gcloud anthos config controller get-config-connector-identity main --location=us-central1
```

- `--location`: The location (region) of the Anthos Config Controller.

### `get-credentials`

Fetch credentials for a running Anthos Config Controller.

```bash
gcloud anthos config controller get-credentials NAME --location
gcloud anthos config controller get-credentials main --location=us-central1
```

- `--location`: The location (region) of the Anthos Config Controller.

### `list`

List Anthos Config Controller instances.

```bash
gcloud anthos config controller list
gcloud anthos config controller list --location=us-central1
gcloud anthos config controller list --full-name
```

- `--location`: ID of the instance-list or fully qualified identifier for the instance-list.…
- `--full-name`: Print the fully specified name of the instance.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
