# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `update-route-policy-term`  ⚠️ write

Updates a term of an existing route policy of a Comute Engine router.

```bash
gcloud compute routers update-route-policy-term NAME --actions --match --policy-name --priority
gcloud compute routers update-route-policy-term example-router --region=router-region --policy-name=example-policy-name --priority=128 --match="destination == '192.168.0.0/24'" --actions="med.set(12345);asPath.prependSequence([1, 2])"
```

- `--policy-name`: Name of the route policy to which the term should be updated.
- `--priority`: Evaluation order of the term within the route policy, specified as an integer…
- `--match`: Common Expression Language (CEL) boolean expression used to match a BGP route.…
- `--actions`: Semicolon separated CEL expressions for the actions to take when the rule…
- `--region`: Region of the router to update. If not specified, you might be prompted to…
