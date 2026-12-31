# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `add-route-policy-term`  ⚠️ write

Adds a new term to an existing route policy of a Compute Engine router.

```bash
gcloud compute routers add-route-policy-term NAME --actions --match --policy-name --priority
gcloud compute routers add-route-policy-term my-router --region=us-central1 --policy-name=my-policy --priority=0 --match="destination == '192.168.0.0/16'" --actions="drop()"
```

- `--policy-name`: Name of the route policy to which to add the term.
- `--priority`: Evaluation priority for the term within the route policy. Specify a unique…
- `--match`: Common Expression Language (CEL) boolean expression that Cloud Router…
- `--actions`: Semicolon separated CEL expressions for the actions to take when the rule…
- `--region`: Region of the router to update. If not specified, you might be prompted to…
