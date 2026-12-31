# `gcloud run domain-mappings`

View and manage your Cloud Run for Anthos domain mappings. Back to [index](index.md).

### `create`  ⚠️ write

Create domain mappings for Cloud Run for Anthos.

```bash
gcloud run domain-mappings create --domain --service
gcloud run domain-mappings create --service=myapp --domain=www.example.com
```

- `--service`: Create domain mapping for the given service.
- `--domain`: ID of the DomainMapping or fully qualified identifier for the DomainMapping.…

Flags: `--force-override`, `--namespace`

### `delete`  ⚠️ write

Delete domain mappings for Cloud Run for Anthos.

```bash
gcloud run domain-mappings delete --domain
gcloud run domain-mappings delete --domain=www.example.com
```

- `--domain`: ID of the DomainMapping or fully qualified identifier for the DomainMapping.…

Flags: `--async`, `--namespace`

### `describe`

Describe domain mappings for Cloud Run for Anthos.

```bash
gcloud run domain-mappings describe --domain
gcloud run domain-mappings describe --domain=www.example.com
```

- `--domain`: ID of the DomainMapping or fully qualified identifier for the DomainMapping.…

Flags: `--namespace`

### `list`

Lists domain mappings for Cloud Run for Anthos.

```bash
gcloud run domain-mappings list
gcloud run domain-mappings list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
