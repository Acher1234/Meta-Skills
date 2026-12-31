# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `create-with-container`  ⚠️ write

*(DEPRECATED)* Creates Compute Engine virtual machine instances running container images.

```bash
gcloud compute instances create-with-container INSTANCE_NAMES …
gcloud compute instances create-with-container instance-1             --container-image=gcr.io/google-containers/busybox             --container-command='echo "Hello world"'
gcloud compute instances create-with-container instance-1             --container-image=gcr.io/google-containers/busybox --container-privileged
```

- `--zone`: Zone of the instances to create. If not specified, you might be prompted to…
- `--container-image`: Full container image name, which should be pulled onto VM instance, eg.…
- `--container-command`: Specifies what executable to run when the container starts (overrides default…
- `--container-privileged`: Specify whether to run container in privileged mode. Default:…

Flags: `--accelerator`, `--address`, `--boot-disk-auto-delete`, `--boot-disk-device-name`, `--boot-disk-interface`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--boot-disk-size`, `--boot-disk-type`, `--can-ip-forward`, `--confidential-compute`, `--confidential-compute-type`, `--container-arg`, `--container-env`, `--container-env-file`, `--container-mount-disk`, `--container-mount-host-path`, `--container-mount-tmpfs`, `--container-restart-policy`, `--container-stdin` (+68 more: `--help`)
