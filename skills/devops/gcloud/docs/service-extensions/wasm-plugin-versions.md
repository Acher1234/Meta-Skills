# `gcloud service-extensions wasm-plugin-versions`

Interact with and manage Service Extensions `WasmPluginVersions`. Back to [index](index.md).

### `create`  ⚠️ write

Create a `WasmPluginVersion` resource.

```bash
gcloud service-extensions wasm-plugin-versions create WASM_PLUGIN_VERSION --image
gcloud service-extensions wasm-plugin-versions create my-plugin-version --wasm-plugin=my-plugin
```

- `--image`: URI of the image containing the plugin's Wasm module, stored in the Artifact…
- `--location`: The location ID. To set the `location` attribute: * provide the argument…
- `--wasm-plugin`: The ID of the `WasmPlugin`. To set the `wasm-plugin` attribute: * provide the…

Flags: `--async`, `--description`, `--labels`, `--plugin-config`, `--plugin-config-file`, `--plugin-config-uri`

### `delete`  ⚠️ write

Delete a `WasmPluginVersion` resource.

```bash
gcloud service-extensions wasm-plugin-versions delete WASM_PLUGIN_VERSION
gcloud service-extensions wasm-plugin-versions delete my-plugin-version
```

- `--location`: The location ID. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--wasm-plugin`

### `describe`

Show details about a `WasmPluginVersion` resource.

```bash
gcloud service-extensions wasm-plugin-versions describe WASM_PLUGIN_VERSION
gcloud service-extensions wasm-plugin-versions describe my-plugin-version
```

- `--location`: The location ID. To set the `location` attribute: * provide the argument…

Flags: `--wasm-plugin`

### `list`

List all `WasmPluginVersion` resources for a `WasmPlugin`.

```bash
gcloud service-extensions wasm-plugin-versions list --wasm-plugin
gcloud service-extensions wasm-plugin-versions list --wasm-plugin=WASM_PLUGIN
```

- `--wasm-plugin`: ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. To set…
- `--location`: The location ID. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
