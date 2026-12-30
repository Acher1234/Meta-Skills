# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `update-container`  ⚠️ write

*(DEPRECATED)* Updates Compute Engine virtual machine instances running container images.

```bash
gcloud compute instances update-container INSTANCE_NAME
gcloud compute instances update-container instance-1         --container-image=gcr.io/google-containers/busybox         --container-command='echo "Hello world"'
gcloud compute instances update-container instance-1         --container-image=gcr.io/google-containers/busybox         --container-privileged
```

- `--zone`: Zone of the instance to update. If not specified, you might be prompted to…
- `--container-image`: Sets container image in the declaration to the specified value. Empty string…
- `--container-command`: Sets command in the declaration to the specified value. Empty string is not…
- `--container-privileged`: Sets permission to run container to the specified value.

Flags: `--container-arg`, `--container-env`, `--container-env-file`, `--container-mount-disk`, `--container-mount-host-path`, `--container-mount-tmpfs`, `--container-restart-policy`, `--container-stdin`, `--container-tty`, `--shielded-integrity-monitoring`, `--shielded-learn-integrity-policy`, `--shielded-secure-boot`, `--shielded-vtpm` (+4 more: `--help`)
