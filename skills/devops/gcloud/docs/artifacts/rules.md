# `gcloud artifacts rules`

Manage Artifact Registry rules. Back to [index](index.md).

### `create`  ⚠️ write

Create an Artifact Registry rule.

```bash
gcloud artifacts rules create RULE --action
gcloud artifacts rules create my-rule --package=my-pkg --action=deny
```

- `--action`: The action the rule would make, can only be DENY or ALLOW. _ACTION_ must be…
- `--location`: Location of the rule. Overrides the default artifacts/location property value…
- `--package`: The package the rule applies to. Empty means the rule is set for the entire…

Flags: `--condition`, `--operation`, `--repository`

### `delete`  ⚠️ write

Delete an Artifact Registry rule.

```bash
gcloud artifacts rules delete RULE
gcloud artifacts rules delete my-repo
```

- `--location`: Location of the rule. Overrides the default artifacts/location property value…

Flags: `--repository`

### `describe`

Describe an Artifact Registry rule.

```bash
gcloud artifacts rules describe RULE
gcloud artifacts rules describe my-rule
```

- `--location`: Location of the rule. Overrides the default artifacts/location property value…

Flags: `--repository`

### `list`

List Artifact Registry rules.

```bash
gcloud artifacts rules list
gcloud artifacts rules list --limit=5
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--repository`, `--sort-by`

### `update`  ⚠️ write

Update an Artifact Registry rule.

```bash
gcloud artifacts rules update RULE
gcloud artifacts rules update my-rule --package=my-pkg --action=deny
```

- `--location`: Location of the rule. Overrides the default artifacts/location property value…
- `--package`: The package the rule applies to.
- `--action`: The action the rule would make, can only be DENY or ALLOW. _ACTION_ must be…

Flags: `--condition`, `--operation`, `--repository`
