# `gcloud builds connections update`

Update Connections in Google Cloud Build. Back to [index](index.md).

### `bitbucket-cloud`  ⚠️ write

Update a Cloud Build Connection of type Bitbucket Cloud.

```bash
gcloud builds connections update bitbucket-cloud CONNECTION
gcloud builds connections update bitbucket-cloud my-bbc-conn --region=us-west1 --workspace=my-workspace
gcloud builds connections update bitbucket-cloud my-bbc-conn --region=us-west1 --authorizer-token-secret-version=projects/myproj/secrets/admin-pat/versions/1
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--workspace`: Workspace of the Bitbucket Cloud instance.
- `--authorizer-token-secret-version`: Secret containing the `repository_read`,`repository_admin`,…

Flags: `--async`, `--read-authorizer-token-secret-version`, `--webhook-secret-secret-version`

### `bitbucket-data-center`  ⚠️ write

Update a Cloud Build Connection of type Bitbucket Data Center.

```bash
gcloud builds connections update bitbucket-data-center CONNECTION
gcloud builds connections update bitbucket-data-center my-gle-conn --region=us-west1 --ssl-ca-file=mycertificate.crt
gcloud builds connections update bitbucket-data-center my-gle-conn --region=us-west1 --authorizer-token-secret-version=projects/myproj/secrets/admin-pat/versions/1
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--ssl-ca-file`: File containing the SSL_CA to be used.
- `--authorizer-token-secret-version`: Secret containing the REPO_ADMIN personal access token.

Flags: `--async`, `--host-uri`, `--read-authorizer-token-secret-version`, `--service-directory-service`

### `github`  ⚠️ write

Update a Cloud Build Connection of type GitHub.

```bash
gcloud builds connections update github CONNECTION
gcloud builds connections update github myconn --region=us-central1 --authorizer-token-secret-version=projects/myproj/secrets/mytoken/versions/1
gcloud builds connections update github myconn --region=us-central1 --app-installation-id=1234
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--authorizer-token-secret-version`: Secret containing the authorizer user's token.
- `--app-installation-id`: Installation ID of the Cloud Build GitHub App.

Flags: `--async`

### `github-enterprise`  ⚠️ write

Update a Cloud Build Connection of type GitHub Enterprise.

```bash
gcloud builds connections update github-enterprise CONNECTION
gcloud builds connections update github-enterprise my-ghe-conn --region=us-west1 --ssl-ca-file=mycertificate.crt
gcloud builds connections update github-enterprise my-ghe-conn --region=us-west1 --app-installation-id=1234
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--ssl-ca-file`: File containing the SSL_CA to be used.
- `--app-installation-id`: Installation ID of the Cloud Build GitHub App.

Flags: `--app-id`, `--app-slug`, `--async`, `--host-uri`, `--private-key-secret-version`, `--service-directory-service`, `--webhook-secret-secret-version`

### `gitlab`  ⚠️ write

Update a Cloud Build Connection of type gitlab.com or GitLab Enterprise.

```bash
gcloud builds connections update gitlab CONNECTION
gcloud builds connections update gitlab my-gle-conn --region=us-west1 --ssl-ca-file=mycertificate.crt
gcloud builds connections update gitlab my-gle-conn --region=us-west1 --authorizer-token-secret-version=projects/myproj/secrets/api-pat/versions/1
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--ssl-ca-file`: File containing the SSL_CA to be used.
- `--authorizer-token-secret-version`: Secret containing the api personal access token.

Flags: `--async`, `--host-uri`, `--read-authorizer-token-secret-version`, `--service-directory-service`
