# `gcloud compute forwarding-rules`

Read and manipulate traffic forwarding rules to network load balancers. Back to [index](index.md).

### `create`  ⚠️ write

Create a forwarding rule to direct network traffic to a load balancer.

```bash
gcloud compute forwarding-rules create NAME (--backend-service \| --target-google-apis-bundle \| --target-grpc-proxy \| --target-http-proxy \| …)
gcloud compute forwarding-rules create RULE_NAME --global --target-http-proxy=PROXY --ports=8080 --address=ADDRESS
gcloud compute forwarding-rules create RULE_NAME --load-balancing-scheme=INTERNAL --backend-service=SERVICE_NAME --subnet=SUBNET_NAME --network=default --region=REGION --ports=80-82
```

- `--target-google-apis-bundle`: Target bundle of Google APIs that will receive forwarded traffic via Private…
- `--target-grpc-proxy`: Name or full URI of the target gRPC proxy resource that receives traffic…
- `--target-http-proxy`: Target HTTP proxy that receives the traffic. For the acceptable ports, see…
- `--backend-service`: Name or fully-qualified URI of the target backend service that receives the…
- `--region`: Region of the forwarding rule to create. If not specified, you might be…

Flags: `--address`, `--address-region`, `--allow-global-access`, `--allow-psc-global-access`, `--backend-service-region`, `--description`, `--disable-automate-dns-zone`, `--global`, `--global-address`, `--global-backend-service`, `--global-ip-collection`, `--global-target-http-proxy`, `--global-target-https-proxy`, `--global-target-tcp-proxy`, `--ip-addresses`, `--ip-collection`, `--ip-collection-region`, `--ip-protocol`, `--ip-version`, `--is-mirroring-collector` (+25 more: `--help`)

### `delete`  ⚠️ write

Delete forwarding rules.

```bash
gcloud compute forwarding-rules delete NAME …
```

- `--region`: Region of the forwarding rules to delete. If not specified, you might be…

Flags: `--global`

### `describe`

Display detailed information about a forwarding rule.

```bash
gcloud compute forwarding-rules describe NAME
```

- `--region`: Region of the forwarding rule to describe. If not specified, you might be…

Flags: `--global`, `--view`

### `export`

Export a forwarding rule.

```bash
gcloud compute forwarding-rules export NAME
gcloud compute forwarding-rules export NAME --destination=<path-to-file>
```

- `--region`: Region of the forwarding rule to export. If not specified, you might be…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

Flags: `--global`

### `import`  ⚠️ write

Import a forwarding rule.

```bash
gcloud compute forwarding-rules import NAME
gcloud compute forwarding-rules import NAME --source=<path-to-file>
```

- `--region`: Region of the forwarding rule to import. If not specified, you might be…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--global`

### `list`

List Google Compute Engine forwarding rules.

```bash
gcloud compute forwarding-rules list [NAME …]
gcloud compute forwarding-rules list
gcloud compute forwarding-rules list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `set-target`  ⚠️ write

Modify a forwarding rule to direct network traffic to a new target.

```bash
gcloud compute forwarding-rules set-target NAME (--backend-service \| --target-grpc-proxy \| --target-http-proxy \| --target-https-proxy \| …)
```

- `--backend-service`: Name or fully-qualified URI of the target backend service that receives the…
- `--target-grpc-proxy`: Name or full URI of the target gRPC proxy resource that receives traffic…
- `--target-http-proxy`: Target HTTP proxy that receives the traffic. For the acceptable ports, see…
- `--target-https-proxy`: Target HTTPS proxy that receives the traffic. For the acceptable ports, see…
- `--region`: Region of the forwarding rule to operate on. If not specified, you might be…

Flags: `--backend-service-region`, `--global`, `--global-backend-service`, `--global-target-http-proxy`, `--global-target-https-proxy`, `--global-target-tcp-proxy`, `--load-balancing-scheme`, `--network`, `--subnet`, `--subnet-region`, `--target-http-proxy-region`, `--target-https-proxy-region`, `--target-instance`, `--target-instance-zone`, `--target-pool`, `--target-pool-region`, `--target-ssl-proxy`, `--target-tcp-proxy`, `--target-tcp-proxy-region`, `--target-vpn-gateway` (+1 more: `--help`)

### `update`  ⚠️ write

Update a Compute Engine forwarding rule.

```bash
gcloud compute forwarding-rules update NAME
gcloud compute forwarding-rules update example-fr --allow-global-access --region=us-central1
gcloud compute forwarding-rules update example-fr --region=us-central1           --update-labels=k0=value1,k1=value2 --remove-labels=k3
```

- `--region`: Region of the forwarding rule to operate on. If not specified, you might be…
- `--allow-global-access`: If True, then clients from all regions can access this internal forwarding…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--allow-psc-global-access`, `--external-managed-backend-bucket-migration-state`, `--external-managed-backend-bucket-migration-testing-percentage`, `--global`, `--load-balancing-scheme`, `--metadata-filter`, `--source-ip-ranges` (+2 more: `--help`)
