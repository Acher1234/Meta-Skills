# `gcloud network-services meshes`

Manage Network Services Meshes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a mesh.

```bash
gcloud network-services meshes delete MESH
gcloud network-services meshes delete my-mesh --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a mesh.

```bash
gcloud network-services meshes describe MESH
gcloud network-services meshes describe my-mesh --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export a mesh.

```bash
gcloud network-services meshes export MESH
gcloud network-services meshes export my-mesh --destination=my-mesh.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import a mesh.

```bash
gcloud network-services meshes import MESH
gcloud network-services meshes import my-mesh --source=my-mesh.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List meshes.

```bash
gcloud network-services meshes list --location
gcloud network-services meshes list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
