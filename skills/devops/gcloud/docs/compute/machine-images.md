# `gcloud compute machine-images`

Read and manage Compute Engine machine image resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to the IAM policy of a Compute Engine machine image.

```bash
gcloud compute machine-images add-iam-policy-binding MACHINE_IMAGE --member --role
gcloud compute machine-images add-iam-policy-binding my-image --member='user:test-user@gmail.com' --role='roles/compute.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `create`  ⚠️ write

Create a Compute Engine machine image.

```bash
gcloud compute machine-images create IMAGE --source-instance
gcloud compute machine-images create my-machine-image --source-instance=example-source --source-instance-zone=us-central1-a
```

- `--source-instance`: The source instance to create a machine image from.
- `--source-instance-zone`: Zone of the instance to operate on. If not specified and the `compute/zone`…

Flags: `--csek-key-file`, `--description`, `--exclude-disks`, `--guest-flush`, `--include-disks`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--require-csek-key-create`, `--resource-manager-tags`, `--source-disk-csek-key`, `--storage-location`

### `delete`  ⚠️ write

Delete a Compute Engine machine image.

```bash
gcloud compute machine-images delete IMAGE …
gcloud compute machine-images delete my-machine-image
```

### `describe`

Describe a Compute Engine machine image.

```bash
gcloud compute machine-images describe IMAGE
gcloud compute machine-images describe my-machine-image
```

### `get-iam-policy`

Get the IAM policy for a Compute Engine machine image.

```bash
gcloud compute machine-images get-iam-policy MACHINE_IMAGE
gcloud compute machine-images get-iam-policy my-machine-image
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `import`  ⚠️ write

*(DEPRECATED)* Create a Compute Engine machine image from virtual appliance in OVA/OVF format.

```bash
gcloud compute machine-images import IMAGE --cmd-deprecated --source-uri
gcloud compute machine-images import my-machine-image --source-uri=gs://my-bucket/my-dir
```

- `--cmd-deprecated`: The command you're using is deprecated and will be removed by December 31,…
- `--source-uri`: Cloud Storage path to one of: OVF descriptor OVA file Directory with OVF…
- `--zone`: Zone of the machine image to import. The zone in which to perform the import…

Flags: `--async`, `--byol`, `--can-ip-forward`, `--cloudbuild-service-account`, `--compute-service-account`, `--custom-cpu`, `--custom-extensions`, `--custom-memory`, `--custom-vm-type`, `--description`, `--guest-environment`, `--guest-flush`, `--guest-os-features`, `--labels`, `--log-location`, `--machine-type`, `--network`, `--network-tier`, `--os`, `--restart-on-failure` (+9 more: `--help`)

### `list`

List Google Compute Engine machine images.

```bash
gcloud compute machine-images list
gcloud compute machine-images list
gcloud compute machine-images list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from the IAM policy of a Compute Engine machine image.

```bash
gcloud compute machine-images remove-iam-policy-binding MACHINE_IMAGE --member --role
gcloud compute machine-images remove-iam-policy-binding my-image --member='user:test-user@gmail.com' --role='roles/compute.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine machine image.

```bash
gcloud compute machine-images set-iam-policy MACHINE_IMAGE POLICY_FILE
gcloud compute machine-images set-iam-policy my-image policy.json
```

### `test-iam-permissions`

Test IAM permissions for a Compute Engine machine image.

```bash
gcloud compute machine-images test-iam-permissions MACHINE_IMAGE --permissions
gcloud compute machine-images test-iam-permissions my-machine-image --permissions=compute.machineImages.getIamPolicy
```

- `--permissions`: Permissions to be tested.
