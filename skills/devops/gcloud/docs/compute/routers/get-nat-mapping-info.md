# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `get-nat-mapping-info`

Display NAT Mapping information in a router.

```bash
gcloud compute routers get-nat-mapping-info NAME
gcloud compute routers get-nat-mapping-info r1 --region=us-central1
```

- `--region`: Region of the router to get NAT mapping info. If not specified, you might be…

Flags: `--filter`, `--limit`, `--nat-name`, `--page-size`, `--sort-by`
