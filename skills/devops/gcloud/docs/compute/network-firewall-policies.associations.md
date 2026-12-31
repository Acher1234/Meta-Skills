# `gcloud compute network-firewall-policies associations`

Read and manipulate Compute Engine network firewall policy associations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new association between a firewall policy and a network.

```bash
gcloud compute network-firewall-policies associations create --firewall-policy --network
gcloud compute network-firewall-policies associations create --firewall-policy=my-policy --network=my-network --name=my-association --global-firewall-policy
gcloud compute network-firewall-policies associations create --firewall-policy=my-policy --network=my-network --name=my-association --firewall-policy-region=region-a
```

- `--firewall-policy`: Name of the network firewall policy to associate with a target resource, such…
- `--network`: Name of the network with which the association is created.
- `--name`: Name of the association.
- `--global-firewall-policy`: Indicate that the associated network firewall policy is a global resource.…
- `--firewall-policy-region`: Region of the network firewall policy for which to create the association,…

Flags: `--associated-policy-to-be-replaced`, `--priority`, `--replace-association-on-target`

### `delete`  ⚠️ write

Delete a new association between a firewall policy and an network or folder resource.

```bash
gcloud compute network-firewall-policies associations delete --firewall-policy --name
gcloud compute network-firewall-policies associations delete --firewall-policy=my-policy --name=my-association --global-firewall-policy
gcloud compute network-firewall-policies associations delete --firewall-policy=my-policy --name=my-association --firewall-policy-region=region-a
```

- `--firewall-policy`: Name of the network firewall policy from which to delete the association. This…
- `--name`: Name of the association to delete.
- `--global-firewall-policy`: Indicate that the referenced network firewall policy is global in scope. When…
- `--firewall-policy-region`: Google Cloud region string (for example, `us-central1`) of the network…

### `update`  ⚠️ write

Update association between a firewall policy and a network.

```bash
gcloud compute network-firewall-policies associations update --firewall-policy --name --priority
gcloud compute network-firewall-policies associations update --firewall-policy=my-policy --name=my-association --firewall-policy-region=region-a --priority=new-priority
```

- `--firewall-policy`: Firewall policy ID with which to update association.
- `--name`: Name of the association.
- `--priority`: Priority of the association.
- `--firewall-policy-region`: Region of the firewall policy to update. Overrides the default…

Flags: `--global-firewall-policy`
