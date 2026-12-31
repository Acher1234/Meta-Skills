# `gcloud compute global-vm-extension-policies`

Compute Engine global VM extension policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine global VM extension policy.

```bash
gcloud compute global-vm-extension-policies create NAME --extensions
gcloud compute global-vm-extension-policies create test-policy-name         --description="test policy"         --extensions=extension1,extension2         --version=extension1=version1,extension2=version2         --config=extension1="config1",extension2="config2"         --inclusion-labels=env=prod         --inclusion-labels=env=preprod,workload=load-test         --rollout-predefined-plan=slow_rollout         --priority=1000
```

- `--extensions`: One or more extensions to be added to the policy.
- `--description`: An optional text description for the extension policy.
- `--version`: A comma separated key:value list where the key is the extension name and the…
- `--config`: Comma-separated list of `KEY=VALUE` pairs defining configuration settings for…
- `--inclusion-labels`: A list of inclusion labels to select the target VMs. The expected format for a…

Flags: `--config-from-file`, `--priority`, `--rollout-conflict-behavior`, `--rollout-custom-plan`, `--rollout-predefined-plan`

### `delete`  ⚠️ write

Delete a Compute Engine global VM extension policy.

```bash
gcloud compute global-vm-extension-policies delete NAME
gcloud compute global-vm-extension-policies delete test-policy-name
```

Flags: `--rollout-custom-plan`, `--rollout-predefined-plan`, `--rollout-retry-uuid`

### `describe`

Describe a Compute Engine global VM extension policy.

```bash
gcloud compute global-vm-extension-policies describe NAME
gcloud compute global-vm-extension-policies describe test-policy-name
```

### `list`

List Compute Engine global VM extension policies.

```bash
gcloud compute global-vm-extension-policies list
gcloud compute global-vm-extension-policies list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Compute Engine global VM extension policy.

```bash
gcloud compute global-vm-extension-policies update NAME --extensions
gcloud compute global-vm-extension-policies update test-policy-name         --description="test policy"         --extensions=extension1,extension2         --version=extension1=version1,extension2=version2         --config=extension1="config1",extension2="config2"         --inclusion-labels=env=prod         --inclusion-labels=env=preprod,workload=load-test         --rollout-predefined-plan=slow_rollout         --priority=1000
```

- `--extensions`: One or more extensions to be added to the policy.
- `--description`: An optional text description for the extension policy.
- `--version`: A comma separated key:value list where the key is the extension name and the…
- `--config`: Comma-separated list of `KEY=VALUE` pairs defining configuration settings for…
- `--inclusion-labels`: A list of inclusion labels to select the target VMs. The expected format for a…

Flags: `--config-from-file`, `--priority`, `--rollout-conflict-behavior`, `--rollout-custom-plan`, `--rollout-predefined-plan`, `--rollout-retry-uuid`
