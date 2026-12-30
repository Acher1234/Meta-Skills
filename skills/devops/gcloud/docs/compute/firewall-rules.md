# `gcloud compute firewall-rules`

List, create, update, and delete Compute Engine firewall rules. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine firewall rule.

```bash
gcloud compute firewall-rules create NAME (--action \| --allow)
gcloud compute firewall-rules create example-service --allow=tcp:8080 --description="Allow incoming traffic on TCP port 8080" --direction=INGRESS
gcloud compute firewall-rules create tcp-rule --allow=tcp:80 --source-ranges="10.0.0.0/22,10.0.0.0/14" --description="Narrowing TCP traffic"
```

- `--action`: The action for the firewall rule: whether to allow or deny matching traffic.…
- `--allow`: A list of protocols and ports whose traffic will be allowed. The protocols…
- `--description`: A textual description for the firewall rule.
- `--direction`: If direction is NOT specified, then default is to apply on incoming traffic.…
- `--source-ranges`: A list of IP address blocks that are allowed to make inbound connections that…

Flags: `--destination-ranges`, `--disabled`, `--enable-logging`, `--logging-metadata`, `--network`, `--priority`, `--resource-manager-tags`, `--rules`, `--source-service-accounts`, `--source-tags`, `--target-service-accounts`, `--target-tags`

### `delete`  ⚠️ write

Delete Compute Engine firewall rules.

```bash
gcloud compute firewall-rules delete NAME …
```

### `describe`

Describe a Compute Engine firewall rule.

```bash
gcloud compute firewall-rules describe NAME
```

### `list`

List Compute Engine firewall rules.

```bash
gcloud compute firewall-rules list [NAME …]
gcloud compute firewall-rules list
gcloud compute firewall-rules list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`

### `update`  ⚠️ write

Update a firewall rule.

```bash
gcloud compute firewall-rules update NAME
gcloud compute firewall-rules update RULE --enable-logging
```

- `--enable-logging`: Enable logging for the firewall rule. Logs will be exported to StackDriver.…

Flags: `--allow`, `--description`, `--destination-ranges`, `--disabled`, `--logging-metadata`, `--priority`, `--rules`, `--source-ranges`, `--source-service-accounts`, `--source-tags`, `--target-service-accounts`, `--target-tags`
