# `gcloud anthos`

Anthos command Group. Back to [index](index.md).

### `create-login-config`  ⚠️ write

Generates a login configuration file.

```bash
gcloud anthos create-login-config --kubeconfig
gcloud anthos create-login-config --kubeconfig 'my-kube-config.yaml'
gcloud anthos create-login-config --kubeconfig 'my-kube-config.yaml' --output 'myconfg.yaml'
```

- `--kubeconfig`: Specifies the input kubeconfig file to access user cluster for login…
- `--output`: Destination to write login configuration file. Defaults to…

Flags: `--merge-from`
