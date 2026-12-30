# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `get-nat-ip-info`

Display NAT IP information in a router.

```bash
gcloud compute routers get-nat-ip-info NAME
gcloud compute routers get-nat-ip-info r1 --region=us-central1
gcloud compute routers get-nat-ip-info r1 --region=us-central1 --nat-name="nat1"
```

- `--region`: Region of the router to get NAT IP info. If not specified, you might be…
- `--nat-name`: The NAT name to filter out NAT IP information
