# `gcloud model-armor floorsettings`

Manage FloorSettings resources. Back to [index](index.md).

### `describe`

Describe the FloorSetting resource.

```bash
gcloud model-armor floorsettings describe
```

Flags: `--full-uri`

### `update`  ⚠️ write

Update a Model Armor floor setting.

```bash
gcloud model-armor floorsettings update --full-uri
```

- `--full-uri`: Full uri of the floor setting

Flags: `--advanced-config-deidentify-template`, `--advanced-config-inspect-template`, `--basic-config-filter-enforcement`, `--csam-filter-settings-confidence-level`, `--csam-filter-settings-enforcement`, `--data-residency-compliant`, `--enable-floor-setting-enforcement`, `--enable-google-mcp-server-cloud-logging`, `--enable-multi-language-detection`, `--enable-vertex-ai-cloud-logging`, `--google-mcp-server-apis`, `--google-mcp-server-enforcement-type`, `--malicious-uri-filter-settings-enforcement`, `--pi-and-jailbreak-filter-settings-confidence-level`, `--pi-and-jailbreak-filter-settings-enforcement`, `--rai-settings-filters`, `--vertex-ai-enforcement-type` (+9 more: `--help`)
