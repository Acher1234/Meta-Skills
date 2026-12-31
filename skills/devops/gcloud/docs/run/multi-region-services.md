# `gcloud run multi-region-services`

Manage your Cloud Run multi-region services. Back to [index](index.md).

### `delete`  ⚠️ write

Deletes a multi-region service.

```bash
gcloud run multi-region-services delete SERVICE
gcloud run multi-region-services delete <service-name>
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--namespace`

### `describe`

Command to describe a multi-region service.

```bash
gcloud run multi-region-services describe SERVICE
gcloud run multi-region-services describe <service-name>
gcloud run multi-region-services describe <service-name> --format=yaml
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--namespace`

### `list`

List available multi-region services.

```bash
gcloud run multi-region-services list
gcloud run multi-region-services list
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `replace`  ⚠️ write

Create or Update multi-region service from YAML.

```bash
gcloud run multi-region-services replace [FILE]
gcloud run multi-region-services replace myservice.yaml
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--dry-run`, `--regions`

### `update`  ⚠️ write

Update environment variables, add/remove regions, and other configuration settings in Multi-Region Services.

```bash
gcloud run multi-region-services update [SERVICE]
gcloud run multi-region-services update myservice --update-env-vars=KEY1=VALUE1,KEY2=VALUE2
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--update-env-vars`: List of key-value pairs to set as environment variables.

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--concurrency`, `--container`, `--cpu`, `--cpu-boost`, `--cpu-throttling`, `--default-url`, `--depends-on`, `--deploy-health-check`, `--encryption-key-shutdown-hours`, `--env-vars-file`, `--execution-environment`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy`, `--iap` (+64 more: `--help`)
