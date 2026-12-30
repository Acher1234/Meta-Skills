# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `create-auto`  ⚠️ write

Create an Autopilot cluster for running containers.

```bash
gcloud container clusters create-auto NAME
gcloud container clusters create-auto sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

Flags: `--additive-vpc-scope-dns-domain`, `--aggregation-ca`, `--anonymous-authentication-config`, `--async`, `--auto-monitoring-scope`, `--autopilot-general-profile`, `--autopilot-privileged-admission`, `--autoprovisioning-enable-insecure-kubelet-readonly-port`, `--autoprovisioning-network-tags`, `--autoprovisioning-resource-manager-tags`, `--binauthz-evaluation-mode`, `--boot-disk-kms-key`, `--cluster-ca`, `--cluster-ipv4-cidr`, `--cluster-scale-to-zero-delay`, `--cluster-secondary-range-name`, `--cluster-version`, `--confidential-node-type`, `--containerd-config-from-file`, `--control-plane-disk-encryption-key` (+84 more: `--help`)
