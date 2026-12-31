# `gcloud builds connections create`

Create Connections in Google Cloud Build. Back to [index](index.md).

### `bitbucket-cloud`  ⚠️ write

Create a Cloud Build Connection for Bitbucket Cloud.

```bash
gcloud builds connections create bitbucket-cloud CONNECTION --authorizer-token-secret-version --read-authorizer-token-secret-version --webhook-secret-secret-version --workspace
gcloud builds connections create bitbucket-cloud my-bitbucket-conn --project=myproj --region=us-central1 --workspace=my-workspace --read-authorizer-token-secret-version=projects/myproj/secrets/read-pat/versions/1 --authorizer-token-secret-version=projects/myproj/secrets/admin-pat/versions/1 --webhook-secret-secret-version=projects/myproj/secrets/whsecret/versions/1
```

- `--workspace`: Workspace of the Bitbucket Cloud instance.
- `--read-authorizer-token-secret-version`: Secret containing the `repository_read` repository/project/workspace access…
- `--authorizer-token-secret-version`: Secret containing the `repository_read`,`repository_admin`,…
- `--webhook-secret-secret-version`: Secret containing the webhook secret string for validating webhook events sent…
- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `bitbucket-data-center`  ⚠️ write

Create a Cloud Build Connection for Bitbucket Data Center.

```bash
gcloud builds connections create bitbucket-data-center CONNECTION --authorizer-token-secret-version --read-authorizer-token-secret-version --webhook-secret-secret-version
gcloud builds connections create bitbucket-data-center my-bitbucket-conn --project=myproj --region=us-central1 --host-uri=https://bitbucket-server.net --read-authorizer-token-secret-version=projects/myproj/secrets/read-pat/versions/1 --authorizer-token-secret-version=projects/myproj/secrets/admin-pat/versions/1 --webhook-secret-secret-version=projects/myproj/secrets/whsecret/versions/1
gcloud builds connections create bitbucket-data-center my-private-bitbucket-conn --host-uri=https://my.private-bitbucket-server.net --project=myproj --region=us-central1 --service-directory-service=projects/myproj/namespaces/x/services/mysds --ssl-ca-file=mycertificate.crt --authorizer-token-secret-version=projects/myproj/secrets/admin-pat/versions/1 --read-authorizer-token-secret-version=projects/myproj/secrets/read-pat/versions/1 --webhook-secret-secret-version=projects/myproj/secrets/whsecret/versions/1
```

- `--read-authorizer-token-secret-version`: Secret containing the REPO_READ personal access token.
- `--authorizer-token-secret-version`: Secret containing the REPO_ADMIN personal access token.
- `--webhook-secret-secret-version`: Secret containing the webhook secret string for validating webhook events sent…
- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--host-uri`: URI of the Bitbucket Data Center instance.

Flags: `--async`, `--service-directory-service`, `--ssl-ca-file`

### `github`  ⚠️ write

Create a Cloud Build Connection of type GitHub.

```bash
gcloud builds connections create github CONNECTION
gcloud builds connections create github myconn --project=myproj --region=us-central1
gcloud alpha builds connections describe myconn
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…

Flags: `--app-installation-id`, `--async`, `--authorizer-token-secret-version`

### `github-enterprise`  ⚠️ write

Create a Cloud Build Connection of type GitHub Enterprise.

```bash
gcloud builds connections create github-enterprise CONNECTION --host-uri
gcloud builds connections create github-enterprise my-ghe-conn --project=myproj --region=us-central1 --host-uri=https://my.ghe-server.net --service-directory-service=projects/myproj/namespaces/x/services/mysds
gcloud alpha builds connections describe my-ghe-conn --region=us-central1
```

- `--host-uri`: URI of the GitHub Enterprise server.
- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--service-directory-service`: Service Directory service resource to use for accessing the GitHub Enterprise…

Flags: `--app-id`, `--app-installation-id`, `--app-slug`, `--async`, `--private-key-secret-version`, `--ssl-ca-file`, `--webhook-secret-secret-version`

### `gitlab`  ⚠️ write

Create a Cloud Build Connection for gitlab.com or GitLab Enterprise.

```bash
gcloud builds connections create gitlab CONNECTION --authorizer-token-secret-version --read-authorizer-token-secret-version --webhook-secret-secret-version
gcloud builds connections create gitlab my-gitlab-conn --project=myproj --region=us-central1 --read-authorizer-token-secret-version=projects/myproj/secrets/read-pat/versions/1 --authorizer-token-secret-version=projects/myproj/secrets/api-pat/versions/1 --webhook-secret-secret-version=projects/myproj/secrets/whsecret/versions/1
gcloud builds connections create gitlab my-gle-conn --host-uri=https://my.gle-server.net --project=myproj --region=us-central1 --authorizer-token-secret-version=projects/myproj/secrets/api-pat/versions/1 --read-authorizer-token-secret-version=projects/myproj/secrets/read-pat/versions/1 --webhook-secret-secret-version=projects/myproj/secrets/whsecret/versions/1
```

- `--read-authorizer-token-secret-version`: Secret containing the read_api personal access token.
- `--authorizer-token-secret-version`: Secret containing the api personal access token.
- `--webhook-secret-secret-version`: Secret containing the webhook secret string for validating webhook events sent…
- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--host-uri`: URI of the GitLab instance.

Flags: `--async`, `--service-directory-service`, `--ssl-ca-file`
