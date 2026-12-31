# `gcloud anthos auth`

Authenticate clusters using the Anthos client. Back to [index](index.md).

### `login`  ⚠️ write

Authenticate clusters using the Anthos client.

```bash
gcloud anthos auth login
gcloud anthos auth login --cluster=testcluster --login-config=kubectl-anthos-config.yaml
gcloud anthos auth login  --cluster=testcluster --login-config=kubectl-anthos-config.yaml --kubeconfig=my.kubeconfig
```

- `--cluster`: Cluster to authenticate against. If no cluster is specified, the command will…
- `--login-config`: Specifies the configuration yaml file for login. Can be a file path or a URL.
- `--kubeconfig`: Specifies the destination kubeconfig file where credentials will be stored.

Flags: `--dry-run`, `--login-config-cert`, `--remote-bootstrap`, `--server`, `--set-preferred-auth`, `--user` (+1 more: `--help`)
