# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `reconcile-networking`  ⚠️ write

Reconciles network infrastructure for a Cloud SQL instance.

```bash
gcloud sql instances reconcile-networking INSTANCE
gcloud sql instances reconcile-networking instance-foo --psc-dns
gcloud sql instances reconcile-networking instance-foo --psc-dns --networks=projects/p1/global/networks/n1,projects/p2/global/networks/n2
```

- `--psc-dns`: Reconciles the instance's Private Service Connect (PSC) DNS records. If the…
- `--networks`: List of specific consumer VPC networks to reconcile, specified as full…

Flags: `--async`, `--force`
