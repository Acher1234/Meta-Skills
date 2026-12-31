# `gcloud access-context-manager`

Manage Access Context Manager resources. Back to [index](index.md).

### `lookup-configured-perimeter`

Look up the configured VPC Service Controls service perimeter for a resource.

```bash
gcloud access-context-manager lookup-configured-perimeter --resource
gcloud access-context-manager lookup-configured-perimeter --resource=projects/1234567890
gcloud access-context-manager lookup-configured-perimeter --resource=folders/FOLDER_ID
```

- `--resource`: The resource to look up effective service perimeters for. Format:…
