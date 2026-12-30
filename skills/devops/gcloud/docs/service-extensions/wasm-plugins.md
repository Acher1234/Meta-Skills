# `gcloud service-extensions wasm-plugins`

Interact with and manage Service Extensions `WasmPlugins`. Back to [index](index.md).

### `create`  ⚠️ write

Create a `WasmPlugin` resource.

```bash
gcloud service-extensions wasm-plugins create WASM_PLUGIN
gcloud service-extensions wasm-plugins create my-plugin --main-version=v1
```

- `--location`: The location ID. To set the `location` attribute: * provide the argument…
- `--main-version`: ID of the `WasmPluginVersion` resource that will be created for that…

Flags: `--async`, `--description`, `--image`, `--kms-key-name`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--log-config`, `--plugin-config`, `--plugin-config-file`, `--plugin-config-uri`

### `delete`  ⚠️ write

Delete a `WasmPlugin` resource.

```bash
gcloud service-extensions wasm-plugins delete WASM_PLUGIN
gcloud service-extensions wasm-plugins delete my-plugin
```

- `--location`: The location ID. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Show details about a `WasmPlugin` resource.

```bash
gcloud service-extensions wasm-plugins describe WASM_PLUGIN
gcloud service-extensions wasm-plugins describe my-plugin
```

- `--location`: The location ID. To set the `location` attribute: * provide the argument…

### `list`

List all `WasmPlugin` resources.

```bash
gcloud service-extensions wasm-plugins list
gcloud service-extensions wasm-plugins list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a `WasmPlugin` resource.

```bash
gcloud service-extensions wasm-plugins update WASM_PLUGIN
gcloud service-extensions wasm-plugins update my-plugin --main-version=new-version
gcloud service-extensions wasm-plugins update my-plugin --main-version=v1
```

- `--location`: The location ID. To set the `location` attribute: * provide the argument…
- `--main-version`: The ID of the `WasmPluginVersion` that should be the currently serving one.…

Flags: `--async`, `--description`, `--image`, `--kms-key-name`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--log-config`, `--plugin-config`, `--plugin-config-file`, `--plugin-config-uri`
