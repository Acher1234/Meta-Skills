# `gcloud deploy`

Create and manage Cloud Deploy resources. Back to [index](index.md).

### `apply`  ⚠️ write

Applies a yaml configuration containing Delivery Pipeline(s), Target(s), Custom Target Type(s), Deploy Policy(ies), and Automation(s) declarative definitions.

```bash
gcloud deploy apply --file
gcloud deploy apply --file=deploy.yaml --region=us-central1
```

- `--file`: Path to yaml file containing Delivery Pipeline(s), Target(s) declarative…
- `--region`: ID of the location or fully qualified identifier for the location. To set the…

### `delete`  ⚠️ write

Deletes Delivery Pipeline(s), Target(s), Custom Target Type(s), and Automation(s) in a yaml configuration.

```bash
gcloud deploy delete --file
gcloud deploy delete --file=deploy.yaml --region=us-central1
```

- `--file`: Path to yaml file containing Delivery Pipeline(s), Target(s) declarative…
- `--region`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--force`

### `get-config`

Get the Cloud Deploy config for the provided region and project.

```bash
gcloud deploy get-config
gcloud deploy get-config --project=test-project --region=us-central1
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…
