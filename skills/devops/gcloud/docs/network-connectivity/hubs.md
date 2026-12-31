# `gcloud network-connectivity hubs`

Manage Network Connectivity Center hubs. Back to [index](index.md).

### `accept-spoke`  ⚠️ write

Accept a spoke into a hub.

```bash
gcloud network-connectivity hubs accept-spoke HUB --spoke
gcloud network-connectivity hubs accept-spoke my-hub --spoke="projects/spoke-project/locations/global/spokes/my-spoke"
```

- `--spoke`: URI of the spoke to accept

Flags: `--async`

### `accept-spoke-update`  ⚠️ write

Accept a proposal to update a spoke in a hub.

```bash
gcloud network-connectivity hubs accept-spoke-update HUB --spoke --spoke-etag
gcloud network-connectivity hubs accept-spoke-update my-hub --spoke="projects/spoke-project/locations/global/hubs/my-spoke" --spoke-etag=etag
```

- `--spoke`: URI of the spoke to accept update
- `--spoke-etag`: Etag of the spoke to accept update

Flags: `--async`

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to the IAM policy of a hub resource.

```bash
gcloud network-connectivity hubs add-iam-policy-binding HUB --member --role
gcloud network-connectivity hubs add-iam-policy-binding my-hub --member="user:username@gmail.com" --role="roles/networkconnectivity.groupUser"
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `create`  ⚠️ write

Create a new hub.

```bash
gcloud network-connectivity hubs create HUB
gcloud network-connectivity hubs create my-hub --description="optional description"
```

- `--description`: Description of the hub.

Flags: `--async`, `--export-psc`, `--export-psc-global-google-apis`, `--export-psc-published-services-and-regional-google-apis`, `--labels`, `--policy-mode`, `--preset-topology`

### `delete`  ⚠️ write

Delete a hub.

```bash
gcloud network-connectivity hubs delete HUB
gcloud network-connectivity hubs delete my-hub
```

Flags: `--async`

### `describe`

Describe a hub.

```bash
gcloud network-connectivity hubs describe HUB
gcloud network-connectivity hubs describe my-hub
```

### `get-iam-policy`

Get the IAM policy for a hub resource.

```bash
gcloud network-connectivity hubs get-iam-policy HUB
gcloud network-connectivity hubs get-iam-policy my-hub
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List hubs.

```bash
gcloud network-connectivity hubs list
gcloud network-connectivity hubs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-spokes`

List hub spokes.

```bash
gcloud network-connectivity hubs list-spokes HUB
gcloud network-connectivity hubs list-spokes HUB --spoke-locations=us-central1,global
gcloud network-connectivity hubs list-spokes HUB --spoke-locations=us-central1 --view=detailed
```

- `--spoke-locations`: Comma-separated list of locations. The locations can be set to 'global' and/or…
- `--view`: Enumeration to control which spoke fields are included in the response. _VIEW_…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `query-status`

Query the status of Private Service Connect propagation for a hub.

```bash
gcloud network-connectivity hubs query-status HUB
gcloud network-connectivity hubs query-status HUB
gcloud network-connectivity hubs query-status HUB --group-by="psc_propagation_status.source_spoke,psc_propagation_status.code"
```

- `--group-by`: Comma-separated list of resource field key names to group by. Aggregated…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `reject-spoke`  ⚠️ write

Reject a spoke from a hub.

```bash
gcloud network-connectivity hubs reject-spoke HUB --spoke
gcloud network-connectivity hubs reject-spoke my-hub --spoke="projects/spoke-project/locations/global/spokes/my-spoke" --details=my-reason
```

- `--spoke`: URI of the spoke to reject
- `--details`: Additional details behind the rejection

Flags: `--async`

### `reject-spoke-update`  ⚠️ write

Reject a proposal to update a spoke in a hub.

```bash
gcloud network-connectivity hubs reject-spoke-update HUB --spoke --spoke-etag
gcloud network-connectivity hubs reject-spoke-update my-hub --spoke="projects/spoke-project/locations/global/hubs/my-spoke" --spoke-etag=etag --details=my-reason
```

- `--spoke`: URI of the spoke to reject update
- `--spoke-etag`: Etag of the spoke to reject update
- `--details`: Additional details behind the rejection

Flags: `--async`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from the IAM policy of a hub resource.

```bash
gcloud network-connectivity hubs remove-iam-policy-binding HUB --member --role
gcloud network-connectivity hubs remove-iam-policy-binding my-hub --member="user:username@gmail.com" --role="roles/networkconnectivity.groupUser"
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `set-iam-policy`  ⚠️ write

Set the IAM policy of a hub resource.

```bash
gcloud network-connectivity hubs set-iam-policy HUB POLICY_FILE
gcloud network-connectivity hubs set-iam-policy my-hub policy.json
```

### `update`  ⚠️ write

Update a hub.

```bash
gcloud network-connectivity hubs update HUB
gcloud network-connectivity hubs update my-hub --description="The new description of my-hub".
```

- `--description`: New description of the hub.

Flags: `--async`, `--export-psc`, `--export-psc-global-google-apis`, `--export-psc-published-services-and-regional-google-apis` (+3 more: `--help`)
