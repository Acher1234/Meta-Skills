# `gcloud edge-cloud networking operations`

Command group for working with Distributed Cloud Edge Network operations. Back to [index](index.md).

### `describe`

Get description of a long-running edge network operation.

```bash
gcloud edge-cloud networking operations describe OPERATION
gcloud edge-cloud networking operations describe projects/my-project/locations/us-east1/operations/123
```

- `--location`: The global location name. To set the `location` attribute: * provide the…

### `wait`

Poll long-running edge network operation until it completes.

```bash
gcloud edge-cloud networking operations wait OPERATION
gcloud edge-cloud networking operations wait projects/my-project/locations/us-east1/operations/123
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
