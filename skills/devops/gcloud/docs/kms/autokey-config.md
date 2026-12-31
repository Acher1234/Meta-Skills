# `gcloud kms autokey-config`

Update and retrieve the AutokeyConfig. Back to [index](index.md).

### `describe`

Describe the AutokeyConfig of a folder or project.

```bash
gcloud kms autokey-config describe (--folder \| --project)
```

- `--folder`: The folder id in which the AutokeyConfig resource exists.
- `--project`: The project id in which the AutokeyConfig resource exists.

### `show-effective-config`  ⚠️ write

Get the effective Cloud KMS AutokeyConfig for a given folder or project.

```bash
gcloud kms autokey-config show-effective-config
```

Flags: `--folder`, `--project`

### `update`  ⚠️ write

Update the AutokeyConfig for a folder or project.

```bash
gcloud kms autokey-config update CONFIG_FILE
```
