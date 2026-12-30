# `gcloud compute reservations`

Manage Compute Engine reservations. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine reservation.

```bash
gcloud compute reservations add-iam-policy-binding RESERVATION --member --role
gcloud compute reservations add-iam-policy-binding my-reservation --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute reservations add-iam-policy-binding my-reservation --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a Compute Engine reservation.

```bash
gcloud compute reservations create RESERVATION (--source-instance-template) --vm-count
gcloud compute reservations create my-reservation --vm-count=1 --source-instance-template=example-instance-template --zone=fake-zone
gcloud compute reservations create my-reservation --vm-count=1 --machine-type=custom-8-10240 --min-cpu-platform="Intel Haswell" --accelerator=count=2,type=nvidia-tesla-v100 --local-ssd=size=375,interface=scsi --zone=fake-zone
```

- `--vm-count`: The number of VM instances that are allocated to this reservation. The value…
- `--source-instance-template`: The url of the instance template that will be used to populate the fields of…
- `--zone`: Zone of the reservation to create. If not specified and the `compute/zone`…
- `--machine-type`: Name of the predefined or custom machine type to reserve (for example,…
- `--min-cpu-platform`: Optional minimum CPU platform of the reservation to create.

Flags: `--accelerator`, `--description`, `--local-ssd`, `--require-specific-reservation`, `--reservation-sharing-policy`, `--resource-manager-tags`, `--resource-policies`, `--share-setting`, `--share-with`

### `delete`  ⚠️ write

Delete a Compute Engine reservation.

```bash
gcloud compute reservations delete RESERVATION
gcloud compute reservations delete my-reservation --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--async`

### `describe`

Show details about a Compute Engine reservation.

```bash
gcloud compute reservations describe RESERVATION
gcloud compute reservations describe my-reservation --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `get-iam-policy`

Get the IAM policy for a Compute Engine reservation.

```bash
gcloud compute reservations get-iam-policy RESERVATION
gcloud compute reservations get-iam-policy my-reservation --zone=my-zone
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Compute Engine reservations.

```bash
gcloud compute reservations list
gcloud compute reservations list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `perform-maintenance`  ⚠️ write

Perform maintenance on a reservation, only applicable to reservations with reservation blocks.

```bash
gcloud compute reservations perform-maintenance RESERVATION
gcloud compute reservations perform-maintenance my-reservation --zone=my-zone --scope=all
```

- `--zone`: Zone of the reservation to perform-maintenance. If not specified and the…
- `--scope`: The maintenance scope to set for the reservation. _SCOPE_ must be one of:…

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine reservation.

```bash
gcloud compute reservations remove-iam-policy-binding RESERVATION --member --role
gcloud compute reservations remove-iam-policy-binding my-reservation --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute reservations remove-iam-policy-binding my-reservation --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine reservation.

```bash
gcloud compute reservations set-iam-policy RESERVATION POLICY_FILE
gcloud compute reservations set-iam-policy my-reservation --zone=ZONE policy.json
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine reservation.

```bash
gcloud compute reservations test-iam-permissions RESERVATION --permissions
gcloud compute reservations test-iam-permissions my-reservation --zone=ZONE --permissions=compute.reservations.get
```

- `--permissions`: The permissions to test.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `update`  ⚠️ write

Update Compute Engine reservations.

```bash
gcloud compute reservations update RESERVATION
gcloud compute reservations update my-reservation --add-share-with=project-1,project-2,project-3 --zone=us-central1-a
gcloud compute reservations update my-reservation --remove-share-with=project-1,project-2,project-3 --zone=us-central1-a
```

- `--zone`: Zone of the reservation to update. If not specified and the `compute/zone`…
- `--add-share-with`: If this reservation is shared (--share-setting is projects), then specify a…
- `--remove-share-with`: A list of specific projects to remove from the list of projects that this…

Flags: `--early-access-maintenance`, `--enable-emergent-maintenance`, `--require-specific-reservation`, `--reservation-sharing-policy`, `--scheduling-type`, `--share-setting`, `--vm-count` (+1 more: `--help`)
