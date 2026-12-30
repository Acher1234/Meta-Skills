# `gcloud container ai profiles manifests`

Generate optimized Kubernetes manifests. Back to [index](index.md).

### `create`  ⚠️ write

Generate ready-to-deploy Kubernetes manifests with compute, load balancing, and autoscaling capabilities.

```bash
gcloud container ai profiles manifests create --accelerator-type --model --model-server
```

- `--accelerator-type`: The accelerator type.
- `--model`: The model.
- `--model-server`: The model server.

Flags: `--model-bucket-uri`, `--model-server-version`, `--namespace`, `--output`, `--output-path`, `--serving-stack`, `--serving-stack-version`, `--target-itl-milliseconds`, `--target-ntpot-milliseconds`, `--target-ttft-milliseconds`, `--use-case`
