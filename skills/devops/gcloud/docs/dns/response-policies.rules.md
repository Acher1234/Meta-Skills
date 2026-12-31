# `gcloud dns response-policies rules`

Manage your Cloud DNS response policy rules. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new Cloud DNS response policy rule.

```bash
gcloud dns response-policies rules create RESPONSE_POLICY_RULE --dns-name
```

- `--dns-name`: DNS name (wildcard or exact) to apply this rule to.
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--behavior`, `--local-data`, `--response-policy`

### `delete`  ⚠️ write

Deletes a Cloud DNS response policy rule.

```bash
gcloud dns response-policies rules delete RESPONSE_POLICY_RULE
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--response-policy`

### `describe`

Shows details about a Cloud DNS response policy rule.

```bash
gcloud dns response-policies rules describe RESPONSE_POLICY_RULE
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--response-policy`

### `list`

Displays the list of all a Cloud DNS response policy rules.

```bash
gcloud dns response-policies rules list RESPONSE_POLICIES
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a new Cloud DNS response policy rule.

```bash
gcloud dns response-policies rules update RESPONSE_POLICY_RULE
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--behavior`, `--dns-name`, `--local-data`, `--response-policy`
