# `gcloud builds triggers`

Create and manage build triggers for Google Cloud Build. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a build trigger.

```bash
gcloud builds triggers delete TRIGGER
gcloud builds triggers delete MY-TRIGGER
```

- `--region`: The Cloud location for the trigger. To set the `region` attribute: * provide…

### `describe`

Get information about a particular trigger.

```bash
gcloud builds triggers describe TRIGGER
gcloud builds triggers describe MY-TRIGGER
```

- `--region`: The Cloud location for the trigger. To set the `region` attribute: * provide…

### `import`  ⚠️ write

Import a build trigger.

```bash
gcloud builds triggers import --source
gcloud builds triggers import --source=trigger.yaml
```

- `--source`: File path where trigger should be imported from.
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…

### `list`

List Cloud Build triggers for a project.

```bash
gcloud builds triggers list
gcloud builds triggers list
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `run`  ⚠️ write

Run a build trigger.

```bash
gcloud builds triggers run TRIGGER
gcloud builds triggers run MY-TRIGGER --branch=master
```

- `--region`: The Cloud location for the trigger. To set the `region` attribute: * provide…
- `--branch`: Branch to run.

Flags: `--sha`, `--substitutions`, `--tag`
