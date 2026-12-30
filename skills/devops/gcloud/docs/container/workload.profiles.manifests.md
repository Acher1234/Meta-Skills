# `gcloud container workload profiles manifests`

Generate optimized Kubernetes manifests. Back to [index](index.md).

### `create`  ⚠️ write

Generate optimized Kubernetes manifests for a given workload profile.

```bash
gcloud container workload profiles manifests create --cluster-version --workload
```

- `--cluster-version`: The GKE version to generate the manifest for.
- `--workload`: The name of the optimization set to generate the manifest for. This specifies…

Flags: `--options`, `--output`, `--output-path`
