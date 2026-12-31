# `gcloud compute zone-vm-extension-policies`

Compute Engine zone VM extension policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine zone VM extension policy.

```bash
gcloud compute zone-vm-extension-policies create NAME --extensions
gcloud compute zone-vm-extension-policies create test-policy-name         --description="test policy"         --extensions=extension1,extension2         --version=extension1=version1,extension2=version2         --config=extension1="config1",extension2="config2"         --inclusion-labels=env=prod         --inclusion-labels=env=preprod,workload=load-test         --priority=1000
```

- `--extensions`: One or more extensions to be added to the policy.
- `--zone`: Zone of the zone vm extension policy to create. If not specified and the…
- `--description`: An optional text description for the extension policy.
- `--version`: A comma separated key:value list where the key is the extension name and the…
- `--config`: Comma-separated list of `KEY=VALUE` pairs defining configuration settings for…

Flags: `--config-from-file`, `--inclusion-labels`, `--priority`

### `delete`  ⚠️ write

Delete a Compute Engine zone VM extension policy.

```bash
gcloud compute zone-vm-extension-policies delete NAME
gcloud compute zone-vm-extension-policies delete test-policy-name
```

- `--zone`: Zone of the zone vm extension policy to delete. If not specified and the…

### `describe`

Describe a Compute Engine zone VM extension policy.

```bash
gcloud compute zone-vm-extension-policies describe NAME
gcloud compute zone-vm-extension-policies describe test-policy-name
```

- `--zone`: Zone of the zone vm extension policy to describe. If not specified and the…

### `list`

List Compute Engine zone VM extension policies.

```bash
gcloud compute zone-vm-extension-policies list --zone
gcloud compute zone-vm-extension-policies list --zone=<zone>
```

- `--zone`: The zone to list the extension policies from.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Compute Engine zone VM extension policy.

```bash
gcloud compute zone-vm-extension-policies update NAME --extensions
gcloud compute zone-vm-extension-policies update test-policy-name         --description="test policy"         --extensions=extension1,extension2         --version=extension1=version1,extension2=version2         --config=extension1="config1",extension2="config2"         --inclusion-labels=env=prod         --inclusion-labels=env=preprod,workload=load-test         --priority=1000
```

- `--extensions`: One or more extensions to be added to the policy.
- `--zone`: Zone of the zone vm extension policy to update. If not specified and the…
- `--description`: An optional text description for the extension policy.
- `--version`: A comma separated key:value list where the key is the extension name and the…
- `--config`: Comma-separated list of `KEY=VALUE` pairs defining configuration settings for…

Flags: `--config-from-file`, `--inclusion-labels`, `--priority`
