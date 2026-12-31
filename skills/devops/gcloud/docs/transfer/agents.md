# `gcloud transfer agents`

Manage Transfer Service agents. Back to [index](index.md).

### `delete`  ⚠️ write

Delete Transfer Service transfer agents.

```bash
gcloud transfer agents delete
gcloud transfer agents delete --ids=id1,id2,...
```

- `--ids`: The IDs of the agents you want to delete. Separate multiple agent IDs with…

Flags: `--all`, `--uninstall`

### `install`  ⚠️ write

Install Transfer Service agents.

```bash
gcloud transfer agents install --pool
gcloud transfer agents install --pool=AGENT_POOL
gcloud transfer agents install --creds-file=/example/path.json --pool=AGENT_POOL
```

- `--pool`: The agent pool to associate with the newly installed agent. When creating…
- `--creds-file`: Specify the path to the service account's credentials file. No input required…

Flags: `--count`, `--docker-network`, `--enable-multipart`, `--hdfs-data-transfer-protection`, `--hdfs-namenode-uri`, `--hdfs-username`, `--id-prefix`, `--kerberos-config-file`, `--kerberos-keytab-file`, `--kerberos-service-principal`, `--kerberos-user-principal`, `--logs-directory`, `--memlock-limit`, `--mount-directories`, `--proxy`
