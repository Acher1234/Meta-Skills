# `gcloud compute instance-templates`

Read and manipulate Compute Engine instances templates. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine instance template.

```bash
gcloud compute instance-templates add-iam-policy-binding INSTANCE_TEMPLATE --member --role
gcloud compute instance-templates add-iam-policy-binding my-template --member='user:test-user@gmail.com' --role='roles/compute.admin'
gcloud compute instance-templates add-iam-policy-binding my-template --member='user:test-user@gmail.com' --role='roles/compute.admin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a Compute Engine virtual machine instance template.

```bash
gcloud compute instance-templates create NAME
gcloud compute instance-templates create INSTANCE-TEMPLATE --custom-vm-type=n2 --custom-cpu=2 --custom-memory=9GB
```

- `--region`: Region of the subnetwork to attach. If not specified, you might be prompted to…
- `--custom-vm-type`: Base machine series used to construct a custom machine type when configuring…
- `--custom-cpu`: Number of vCPUs required for a custom machine type configuration. Must be…
- `--custom-memory`: Amount of memory allocated for a custom machine type instance. A size unit can…

Flags: `--accelerator`, `--address`, `--boot-disk-auto-delete`, `--boot-disk-device-name`, `--boot-disk-interface`, `--boot-disk-kms-key`, `--boot-disk-kms-keyring`, `--boot-disk-kms-location`, `--boot-disk-kms-project`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--boot-disk-size`, `--boot-disk-type`, `--can-ip-forward`, `--confidential-compute`, `--confidential-compute-type`, `--configure-disk`, `--create-disk`, `--custom-extensions`, `--description` (+71 more: `--help`)

### `create-with-container`  ⚠️ write

*(DEPRECATED)* Creates a Compute Engine a virtual machine instance template that runs a Docker container.

```bash
gcloud compute instance-templates create-with-container NAME
gcloud compute instance-templates create-with-container instance-template-1             --container-image=gcr.io/google-containers/busybox             --container-command='echo "Hello world"'
gcloud compute instance-templates create-with-container instance-template-1             --container-image=gcr.io/google-containers/busybox             --container-privileged
```

- `--region`: Region of the instance template to create. If not specified, you might be…
- `--container-image`: Full container image name, which should be pulled onto VM instance, eg.…
- `--container-command`: Specifies what executable to run when the container starts (overrides default…
- `--container-privileged`: Specify whether to run container in privileged mode. Default:…

Flags: `--address`, `--boot-disk-auto-delete`, `--boot-disk-device-name`, `--boot-disk-interface`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--boot-disk-size`, `--boot-disk-type`, `--can-ip-forward`, `--confidential-compute`, `--confidential-compute-type`, `--container-arg`, `--container-env`, `--container-env-file`, `--container-mount-disk`, `--container-mount-host-path`, `--container-mount-tmpfs`, `--container-restart-policy`, `--container-stdin`, `--container-tty` (+47 more: `--help`)

### `delete`  ⚠️ write

Delete Compute Engine virtual machine instance templates.

```bash
gcloud compute instance-templates delete NAME …
gcloud compute instance-templates delete INSTANCE-TEMPLATE
```

- `--region`: Region of the instance templates to delete. Overrides the default…

Flags: `--global`

### `describe`

Describe a virtual machine instance template.

```bash
gcloud compute instance-templates describe NAME
gcloud compute instance-templates describe INSTANCE-TEMPLATE
```

- `--region`: Region of the instance template to describe. Overrides the default…

Flags: `--global`

### `export`

Export an instance template.

```bash
gcloud compute instance-templates export NAME
gcloud compute instance-templates export NAME --destination=<path-to-file>
```

- `--region`: Region of the instance template to export. Overrides the default…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

Flags: `--endpoint-mode`, `--global`

### `get-iam-policy`

Get the IAM policy for a Compute Engine instance template.

```bash
gcloud compute instance-templates get-iam-policy INSTANCE_TEMPLATE
gcloud compute instance-templates get-iam-policy my-instance-template
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `import`  ⚠️ write

Import an instance template.

```bash
gcloud compute instance-templates import NAME
gcloud compute instance-templates import NAME --source=<path-to-file>
```

- `--region`: Region of the instance template to import. Overrides the default…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--endpoint-mode`, `--global`

### `list`

List Google Compute Engine instance templates.

```bash
gcloud compute instance-templates list [NAME …]
gcloud compute instance-templates list
gcloud compute instance-templates list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine instance template.

```bash
gcloud compute instance-templates remove-iam-policy-binding INSTANCE_TEMPLATE --member --role
gcloud compute instance-templates remove-iam-policy-binding my-template --member='user:test-user@gmail.com' --role='roles/compute.admin'
gcloud compute instance-templates remove-iam-policy-binding my-template --member='user:test-user@gmail.com' --role='roles/compute.admin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine instance template.

```bash
gcloud compute instance-templates set-iam-policy INSTANCE_TEMPLATE POLICY_FILE
gcloud compute instance-templates set-iam-policy my-template policy.json
```

### `test-iam-permissions`

Test IAM permissions for a Compute Engine instance template.

```bash
gcloud compute instance-templates test-iam-permissions INSTANCE_TEMPLATE --permissions
gcloud compute instance-templates test-iam-permissions my-instance-template --permissions=compute.instanceTemplates.get
```

- `--permissions`: Permissions to be tested.
