# `gcloud edge-cloud container operations`

Command group for working with Kubernetes Edge operations. Back to [index](index.md).

### `describe`

Get description of a long-running edge container operation.

```bash
gcloud edge-cloud container operations describe OPERATION
gcloud edge-cloud container operations describe projects/my-project/locations/us-east1/operations/123
```

- `--location`: The global location name. To set the `location` attribute: * provide the…

### `wait`

Poll long-running edge container operation until it completes.

```bash
gcloud edge-cloud container operations wait OPERATION
gcloud edge-cloud container operations wait projects/my-project/locations/us-east1/operations/123
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
