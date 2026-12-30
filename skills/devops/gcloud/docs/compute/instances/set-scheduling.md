# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-scheduling`  ⚠️ write

Set scheduling options for Compute Engine virtual machines.

```bash
gcloud compute instances set-scheduling INSTANCE_NAME
gcloud compute instances set-scheduling example-instance  --maintenance-policy=TERMINATE --zone=us-central1-b
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--maintenance-policy`: Specifies the behavior of the VMs when their host machines undergo…

Flags: `--discard-local-ssds-at-termination-timestamp`, `--graceful-shutdown`, `--graceful-shutdown-max-duration`, `--host-error-timeout-seconds`, `--instance-termination-action`, `--local-ssd-recovery-timeout`, `--max-run-duration`, `--min-node-cpu`, `--node`, `--node-affinity-file`, `--node-group`, `--preemptible`, `--preemption-notice-duration`, `--provisioning-model`, `--restart-on-failure`, `--skip-guest-os-shutdown`, `--termination-time` (+6 more: `--help`)
