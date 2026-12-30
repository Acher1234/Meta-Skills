# `gcloud model-armor templates`

Manage Template resources. Back to [index](index.md).

### `create`  ⚠️ write

Create Model Armor Template.

```bash
gcloud model-armor templates create TEMPLATE
gcloud model-armor templates create my-template --location=us-central1 --malicious-uri-filter-settings-enforcement=enabled
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--malicious-uri-filter-settings-enforcement`: Tells whether the Malicious URI filter is enabled or disabled.…

Flags: `--advanced-config-deidentify-template`, `--advanced-config-inspect-template`, `--basic-config-filter-enforcement`, `--csam-filter-settings-confidence-level`, `--csam-filter-settings-enforcement`, `--filter-version-selector`, `--filter-version-selector-alias`, `--labels`, `--pi-and-jailbreak-filter-settings-confidence-level`, `--pi-and-jailbreak-filter-settings-enforcement`, `--rai-settings-filters`, `--request-id`, `--template-metadata-custom-llm-response-safety-error-code`, `--template-metadata-custom-llm-response-safety-error-message`, `--template-metadata-custom-prompt-safety-error-code`, `--template-metadata-custom-prompt-safety-error-message`, `--template-metadata-ignore-partial-invocation-failures`, `--template-metadata-log-operations`, `--template-metadata-log-sanitize-operations`

### `delete`  ⚠️ write

Delete Model Armor Template.

```bash
gcloud model-armor templates delete TEMPLATE
gcloud model-armor templates delete my-template --location=us-central1
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…

Flags: `--request-id`

### `describe`

Get Model Armor Template.

```bash
gcloud model-armor templates describe TEMPLATE
gcloud model-armor templates describe my-template --location=us-central1
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…

### `list`

List Model Armor Templates.

```bash
gcloud model-armor templates list --location
gcloud model-armor templates list list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `sanitize-model-response`  ⚠️ write

Sanitize Model Response.

```bash
gcloud model-armor templates sanitize-model-response TEMPLATE
gcloud model-armor templates sanitize-model-response my-template --location=us-central1 --model-response-data="test-model-response"
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…

Flags: `--model-response-data-byte-item-from-file`, `--model-response-data-byte-item-type`, `--model-response-data-text`, `--user-prompt`

### `sanitize-user-prompt`  ⚠️ write

Sanitize User Prompt.

```bash
gcloud model-armor templates sanitize-user-prompt TEMPLATE
gcloud model-armor templates sanitize-user-prompt my-template --location=us-central1 --user-prompt-data="test-user-prompt"
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…

Flags: `--byte-item-data-from-file`, `--byte-item-data-type`, `--user-prompt-data-text`

### `update`  ⚠️ write

Update Model Armor Template.

```bash
gcloud model-armor templates update TEMPLATE
gcloud model-armor templates update my-template --location=us-central1 --clear-labels
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--clear-labels`: Clear labels value and set to empty map.

Flags: `--advanced-config-deidentify-template`, `--advanced-config-inspect-template`, `--basic-config-filter-enforcement`, `--csam-filter-settings-confidence-level`, `--csam-filter-settings-enforcement`, `--filter-version-selector`, `--filter-version-selector-alias`, `--labels`, `--malicious-uri-filter-settings-enforcement`, `--pi-and-jailbreak-filter-settings-confidence-level`, `--pi-and-jailbreak-filter-settings-enforcement`, `--rai-settings-filters`, `--request-id`, `--template-metadata-custom-llm-response-safety-error-code`, `--template-metadata-custom-llm-response-safety-error-message`, `--template-metadata-custom-prompt-safety-error-code`, `--template-metadata-custom-prompt-safety-error-message`, `--template-metadata-ignore-partial-invocation-failures`, `--template-metadata-log-operations`, `--template-metadata-log-sanitize-operations` (+7 more: `--help`)
