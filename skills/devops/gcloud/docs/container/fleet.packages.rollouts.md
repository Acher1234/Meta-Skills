# `gcloud container fleet packages rollouts`

Commands for managing Rollouts. Back to [index](index.md).

### `abort`  ⚠️ write

Abort Rollout resource.

```bash
gcloud container fleet packages rollouts abort ROLLOUT
gcloud container fleet packages rollouts abort 20240318 --fleet-package=cert-manager-app --location=us-central1
```

- `--location`: Google Cloud zone or region for the rollout. To set the `location` attribute:…
- `--fleet-package`: Fleet Package name. To set the `fleet-package` attribute: * provide the…

Flags: `--reason`

### `describe`

Describe Rollout resource.

```bash
gcloud container fleet packages rollouts describe NAME --fleet-package
gcloud container fleet packages rollouts describe 20240318 --fleet-package=cert-manager-app --location=us-central1
```

- `--fleet-package`: Parent Fleet Package of the Rollout.
- `--location`: Google Cloud zone or region.

Flags: `--less`

### `list`

List Rollouts of a Fleet Package.

```bash
gcloud container fleet packages rollouts list --fleet-package
gcloud container fleet packages rollouts list --fleet-package=cert-manager-app --location=us-central1
```

- `--fleet-package`: Parent Fleet Package of the Rollout.
- `--location`: Google Cloud zone or region.

Flags: `--filter`, `--less`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `resume`  ⚠️ write

Resume suspended Rollout.

```bash
gcloud container fleet packages rollouts resume ROLLOUT
gcloud container fleet packages rollouts resume 20240318 --fleet-package=cert-manager-app --location=us-central1
```

- `--location`: Google Cloud zone or region for the rollout. To set the `location` attribute:…
- `--fleet-package`: Fleet Package name. To set the `fleet-package` attribute: * provide the…

Flags: `--reason`

### `suspend`  ⚠️ write

Suspend in-progress Rollout.

```bash
gcloud container fleet packages rollouts suspend ROLLOUT
gcloud container fleet packages rollouts suspend 20240318 --fleet-package=cert-manager-app --location=us-central1
```

- `--location`: Google Cloud zone or region for the rollout. To set the `location` attribute:…
- `--fleet-package`: Fleet Package name. To set the `fleet-package` attribute: * provide the…

Flags: `--reason`
