# `gcloud kms inventory`

Manages the KMS Inventory and Key Tracking commands. Back to [index](index.md).

### `get-protected-resources-summary`

Gets the protected resources summary.

```bash
gcloud kms inventory get-protected-resources-summary --keyname
gcloud kms inventory get-protected-resources-summary --keyname=projects/test-prj/locations/us/keyRings/us-keyring/cryptoKeys/us-key
```

- `--keyname`: ID of the key or fully qualified identifier for the key. To set the `key`…
- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--fallback-scope`, `--keyring`

### `list-keys`

Lists the keys in a project.

```bash
gcloud kms inventory list-keys
gcloud kms inventory list-keys
gcloud kms inventory list-keys --project=jellyfish
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `search-protected-resources`

Searches the resources protected by a key.

```bash
gcloud kms inventory search-protected-resources --keyname --scope
gcloud kms inventory search-protected-resources --keyname=projects/test-prj/locations/us/keyRings/us-keyring/cryptoKeys/us-key --scope=organizations/ORGANIZATION_ID
gcloud kms inventory search-protected-resources --keyname=projects/test-prj/locations/us/keyRings/us-keyring/cryptoKeys/us-key --scope=projects/2345
```

- `--keyname`: ID of the key or fully qualified identifier for the key. To set the `key`…
- `--scope`: The scope of the search, which can be an organization ID or a project ID or a…
- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--filter`, `--keyring`, `--limit`, `--page-size`, `--resource-types`, `--sort-by`, `--uri`
