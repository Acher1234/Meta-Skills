# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `get-screenshot`

Capture a screenshot (JPEG image) of the virtual machine instance's display.

```bash
gcloud compute instances get-screenshot INSTANCE_NAME
gcloud compute instances get-screenshot test-instance --destination=output.jpg
```

- `--zone`: Zone of the instance to get a screenshot from. If not specified, you might be…
- `--destination`: Filename, including the path, to save the screenshot (JPEG image).
