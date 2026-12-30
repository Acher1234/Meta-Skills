# `gcloud apigee products`

Manage Apigee API products. Back to [index](index.md).

### `create`

Create an Apigee API product.

```bash
gcloud apigee products create INTERNAL_NAME
gcloud apigee products create
gcloud apigee products create kitchen-sink --environments=prod --all-proxies --public-access
```

- `--environments`: Environments to which the API product is bound. Requests to environments that…
- `--all-proxies`: Expose all available API proxies and their resources. Must be explicitly…
- `--public-access`: Make this API product visible to developers in the Apigee developer portal.

Flags: `--all-environments`, `--apis`, `--attributes`, `--description`, `--display-name`, `--internal-access`, `--manual-approval`, `--oauth-scopes`, `--organization`, `--private-access`, `--quota`, `--quota-interval`, `--quota-unit`, `--resources`

### `delete`

Delete an Apigee API product.

```bash
gcloud apigee products delete PRODUCT
gcloud apigee products delete product-name
gcloud apigee products delete other-product --organization=org-name
```

- `--organization`: Apigee organization containing the API product. If unspecified, the Cloud…

### `describe`

Describe an Apigee API product.

```bash
gcloud apigee products describe PRODUCT
gcloud apigee products describe product-name
gcloud apigee products describe other-product --organization=org-name
```

- `--organization`: Apigee organization containing the API product. If unspecified, the Cloud…

### `list`

List Apigee API products.

```bash
gcloud apigee products list
gcloud apigee products list
gcloud apigee products list --organization=my-org --format=json
```

- `--organization`: ID of the organization or fully qualified identifier for the organization. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`

Update an existing Apigee API product.

```bash
gcloud apigee products update PRODUCT
gcloud apigee products update my-prod --display-name="Example Project"
gcloud apigee products update my-prod --description="This API is famous for appearing in a YouTube video."
```

- `--display-name`: Name to be displayed in the UI or developer portal to developers registering…
- `--description`: Overview of the API product. Include key information about the API product…

Flags: `--all-apis`, `--all-environments`, `--all-resources`, `--automatic-approval`, `--internal-access`, `--manual-approval`, `--organization`, `--private-access`, `--public-access`, `--quota`, `--quota-interval`, `--quota-unit` (+14 more: `--help`)
