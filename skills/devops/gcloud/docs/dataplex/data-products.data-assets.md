# `gcloud dataplex data-products data-assets`

Manage Dataplex Data Asset resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Dataplex data asset resource.

```bash
gcloud dataplex data-products data-assets create DATA_ASSET --resource
gcloud dataplex data-products data-assets create test-da --data-product=test-dp --location=us-central1 --resource=//SERVICE_NAME/projects/MY_PROJECT/datasets/MY_DATASET/tables/MY_TABLE
```

- `--resource`: Full resource name of the cloud resource represented by the data asset.
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--data-product`: Identifier of the Dataplex Data Product resource. To set the `data-product`…

Flags: `--access-groups`, `--async`, `--labels`

### `delete`  ⚠️ write

Delete a Dataplex data asset resource.

```bash
gcloud dataplex data-products data-assets delete DATA_ASSET
gcloud dataplex data-products data-assets delete test-da --data-product=test-dp --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--data-product`: Identifier of the Dataplex Data Product resource. To set the `data-product`…

Flags: `--async`, `--etag`

### `describe`

Describe a Dataplex data asset resource.

```bash
gcloud dataplex data-products data-assets describe DATA_ASSET
gcloud dataplex data-products data-assets describe test-da --data-product=test-dp --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--data-product`: Identifier of the Dataplex Data Product resource. To set the `data-product`…

### `list`

List Dataplex data asset resources.

```bash
gcloud dataplex data-products data-assets list --data-product
gcloud dataplex data-products data-assets list --data-product=test-dp --location=us-central1
```

- `--data-product`: ID of the data product or fully qualified identifier for the data product. To…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Dataplex data asset resource.

```bash
gcloud dataplex data-products data-assets update DATA_ASSET
gcloud dataplex data-products data-assets update test-da --data-product=test-dp --location=us-central1 --update-labels=k1=v1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--data-product`: Identifier of the Dataplex Data Product resource. To set the `data-product`…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--access-groups`, `--async` (+2 more: `--help`)
