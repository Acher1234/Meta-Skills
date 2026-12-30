# `gcloud compute instances os-inventory`

Read Compute Engine OS Inventory Data and Related Resources. Back to [index](index.md).

### `describe`

Describe a Compute Engine virtual instance's OS inventory data.

```bash
gcloud compute instances os-inventory describe INSTANCE_NAME
```

- `--zone`: Zone of the instance to describe. If not specified, you might be prompted to…

### `list-instances`

List instances with specific OS inventory data values.

```bash
gcloud compute instances os-inventory list-instances
```

Flags: `--filter`, `--inventory-filter`, `--kernel-version`, `--limit`, `--os-shortname`, `--os-version`, `--package-name`, `--package-version`, `--page-size`, `--sort-by`, `--uri`
