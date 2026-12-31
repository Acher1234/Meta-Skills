# `gcloud artifacts vpcsc-config`

Manage Artifact Registry VPC Service Controls configuration for remote repositories. Back to [index](index.md).

### `allow`  ⚠️ write

Allow Artifact Registry remote repositories inside a service perimeter to retrieve data from their upstream sources outside of the perimeter.

```bash
gcloud artifacts vpcsc-config allow
gcloud artifacts vpcsc-config allow --project=my-project --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `deny`  ⚠️ write

Deny access to upstream sources outside the service perimeter for Artifact Registry remote repositories inside the perimeter.

```bash
gcloud artifacts vpcsc-config deny
gcloud artifacts vpcsc-config deny --project=my-project --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `describe`

Describe the current Artifact Registry configuration for VPC Service Controls.

```bash
gcloud artifacts vpcsc-config describe
gcloud artifacts vpcsc-config describe --project=my-project --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
