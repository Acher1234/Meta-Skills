# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `create-cred-config`  ⚠️ write

Create a configuration file for generated credentials.

```bash
gcloud iam workload-identity-pools create-cred-config AUDIENCE (--aws \| --azure \| --credential-source-url \| --executable-command) --output-file
gcloud iam workload-identity-pools create-cred-config projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID --service-account=$EMAIL --credential-source-file=$PATH_TO_OIDC_ID_TOKEN --output-file=credentials.json
gcloud iam workload-identity-pools create-cred-config projects/$PROJECT_NUMBER/locations/$REGION/workloadIdentityPools/$WORKLOAD_POOL_ID/providers/$PROVIDER_ID --service-account=$EMAIL --credential-source-url=$URL_FOR_OIDC_TOKEN --credential-source-headers=Key=Value --output-file=credentials.json
```

- `--aws`: Use AWS.
- `--azure`: Use Azure.
- `--executable-command`: The full command to run to retrieve the credential. Must be an absolute path…
- `--output-file`: Location to store the generated credential configuration file.
- `--credential-source-url`: URL to obtain the credential from.

Flags: `--actor-token-field-name`, `--actor-token-type`, `--app-id-uri`, `--credential-cert-configuration-output-file`, `--credential-cert-path`, `--credential-cert-private-key-path`, `--credential-cert-trust-chain-path`, `--credential-source-field-name`, `--credential-source-file`, `--credential-source-headers`, `--credential-source-type`, `--enable-imdsv2`, `--executable-output-file`, `--executable-timeout-millis`, `--service-account`, `--service-account-token-lifetime-seconds`, `--sts-location`, `--subject-token-type`
