# `gcloud biglake data-product-sharing`

Manage sharing of Knowledge Catalog Data Products or BigLake tables. Back to [index](index.md).

### `publish`  ⚠️ write

Publish a Knowledge Catalog Data Product or BigLake tables to external partners.

```bash
gcloud biglake data-product-sharing publish --connection-catalog (--data-product) --sap-federated-identity-provider --share
```

- `--connection-catalog`: ID of the catalog or fully qualified identifier for the catalog. To set the…
- `--data-product`: The Knowledge Catalog Data Product to publish.
- `--sap-federated-identity-provider`: The resource name of the Workload Identity Federation (WIF) provider resource…
- `--share`: The desired name of the Share as it will be published to

Flags: `--description`, `--iceberg-catalog`, `--short-description`, `--title`

### `unpublish`  ⚠️ write

Unpublish a Knowledge Catalog Data Product or BigLake tables from external partners.

```bash
gcloud biglake data-product-sharing unpublish --connection-catalog --share
gcloud biglake data-product-sharing unpublish --connection-catalog=my-catalog --share=my-share
```

- `--connection-catalog`: ID of the catalog or fully qualified identifier for the catalog. To set the…
- `--share`: Name of the Share to unpublish from external partners.
