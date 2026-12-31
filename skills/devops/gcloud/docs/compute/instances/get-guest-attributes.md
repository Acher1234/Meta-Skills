# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `get-guest-attributes`

Get the Guest Attributes for a compute instance.

```bash
gcloud compute instances get-guest-attributes INSTANCE
gcloud compute instances get-guest-attributes my-instance --query-path=query/path --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--query-path`: Attribute path to query. Can be empty string or of the form `<namespace>/` or…
