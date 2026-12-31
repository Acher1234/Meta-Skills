# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `create`  ⚠️ write

Create a cluster for running containers.

```bash
gcloud container clusters create NAME
gcloud container clusters create sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

Flags: `--accelerator`, `--additional-zones`, `--additive-vpc-scope-dns-domain`, `--addons`, `--aggregation-ca`, `--alpha-cluster-feature-gates`, `--anonymous-authentication-config`, `--async`, `--auto-monitoring-scope`, `--autopilot-cluster-policies`, `--autopilot-general-profile`, `--autopilot-privileged-admission`, `--autopilot-workload-policies`, `--autoprovisioning-config-file`, `--autoprovisioning-enable-insecure-kubelet-readonly-port`, `--autoprovisioning-image-type`, `--autoprovisioning-locations`, `--autoprovisioning-max-surge-upgrade`, `--autoprovisioning-max-unavailable-upgrade`, `--autoprovisioning-min-cpu-platform` (+210 more: `--help`)
