# `gcloud ml video operations`

Command group for working with Cloud Video Intelligence operations. Back to [index](index.md).

### `describe`

Get description of a long-running video analysis operation.

```bash
gcloud ml video operations describe OPERATION
gcloud ml video operations describe projects/my-project/locations/us-east1/operations/123
```

- `--location`: Location of the operation. To set the `location` attribute: * provide the…

### `wait`

Poll long-running video analysis operation until it completes.

```bash
gcloud ml video operations wait OPERATION
gcloud ml video operations wait projects/my-project/locations/us-east1/operations/123
```

- `--location`: Location of the operation. To set the `location` attribute: * provide the…
