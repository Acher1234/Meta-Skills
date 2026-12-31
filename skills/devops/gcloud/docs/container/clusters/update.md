# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `update`  ⚠️ write

Update cluster settings for an existing container cluster.

```bash
gcloud container clusters update NAME (--adaptive-pod-allocation-mode \| --anonymous-authentication-config \| --autopilot-cluster-policies \| --autopilot-general-profile \| …)
gcloud container clusters update sample-cluster --enable-autoscaling
```

- `--anonymous-authentication-config`: Enable or restrict anonymous access to the cluster. When enabled, anonymous…
- `--autopilot-cluster-policies`: Add Autopilot cluster policies to the cluster. Examples: $ {command}…
- `--autopilot-general-profile`: Sets the Autopilot general profile for the cluster; possible values are `none`…
- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…

Flags: `--additional-ip-ranges`, `--additional-pod-ipv4-ranges`, `--additive-vpc-scope-dns-domain`, `--async`, `--auto-monitoring-scope`, `--autopilot-privileged-admission`, `--autopilot-workload-policies`, `--autoprovisioning-cgroup-mode`, `--autoprovisioning-config-file`, `--autoprovisioning-enable-insecure-kubelet-readonly-port`, `--autoprovisioning-image-type`, `--autoprovisioning-locations`, `--autoprovisioning-max-surge-upgrade`, `--autoprovisioning-max-unavailable-upgrade`, `--autoprovisioning-min-cpu-platform`, `--autoprovisioning-network-tags`, `--autoprovisioning-node-pool-soak-duration`, `--autoprovisioning-resource-manager-tags`, `--autoprovisioning-scopes`, `--autoprovisioning-service-account` (+166 more: `--help`)
