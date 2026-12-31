# `gcloud agent-registry skills revisions`

Manage Skill Revision resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Skill Revision.

```bash
gcloud agent-registry skills revisions create REVISION
gcloud agent-registry skills revisions create
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…

Flags: `--async`, `--endpoint-mode`, `--gcs-source-generation`, `--gcs-source-uri`, `--payload`, `--request-id`, `--skill`

### `delete`  ⚠️ write

Delete skillRevisions.

```bash
gcloud agent-registry skills revisions delete REVISION
gcloud agent-registry skills revisions delete
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…

Flags: `--async`, `--endpoint-mode`, `--request-id`, `--skill`

### `describe`

Describe skillRevisions.

```bash
gcloud agent-registry skills revisions describe REVISION
gcloud agent-registry skills revisions describe
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…

Flags: `--endpoint-mode`, `--skill`

### `download`  ⚠️ write

Download the payload of a Skill Revision.

```bash
gcloud agent-registry skills revisions download REVISION --destination
gcloud agent-registry skills revisions download v1 --skill=my-skill --location=us-central1 --destination="./my-skill-payload.zip"
```

- `--destination`: The path (directory or file) where you want to download the payload.
- `--location`: The Cloud location for the revision. To set the `location` attribute: *…
- `--skill`: The Skill ID for the revision. To set the `skill` attribute: * provide the…

Flags: `--allow-overwrite`

### `list`

List skillRevisions.

```bash
gcloud agent-registry skills revisions list --skill
gcloud agent-registry skills revisions list
```

- `--skill`: ID of the skill or fully qualified identifier for the skill. To set the…
- `--location`: The location id of the skill resource. To set the `location` attribute: *…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
