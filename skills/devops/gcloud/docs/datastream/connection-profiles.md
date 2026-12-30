# `gcloud datastream connection-profiles`

Manage Datastream connection profiles. Back to [index](index.md).

### `create`  ⚠️ write

Create a Datastream connection profile.

```bash
gcloud datastream connection-profiles create CONNECTION_PROFILE --display-name --type
gcloud datastream connection-profiles create CONNECTION_PROFILE --location=us-central1 --type=oracle --oracle-password=fakepassword --oracle-username=fakeuser --display-name=my-profile --oracle-hostname=35.188.150.50 --oracle-port=1521 --database-service=ORCL --static-ip-connectivity
gcloud datastream connection-profiles create CONNECTION_PROFILE --location=us-central1 --type=mysql --mysql-password=fakepassword --mysql-username=fakeuser --display-name=my-profile --mysql-hostname=35.188.150.50 --mysql-port=3306 --static-ip-connectivity
```

- `--type`: Type can be MYSQL, ORACLE, POSTGRESQL, SQLSERVER, SALESFORCE, SPANNER,…
- `--display-name`: Friendly name for the connection profile.
- `--location`: The Cloud location for the connection_profile. To set the `location`…
- `--oracle-password`: Password for the user that Datastream will be using to connect to the…
- `--oracle-username`: Username Datastream will use to connect to the database.

Flags: `--bucket`, `--ca-certificate`, `--client-certificate`, `--client-key`, `--database-service`, `--dataverse-environment-url`, `--dataverse-oauth-client-id`, `--dataverse-oauth-client-secret`, `--dataverse-prompt-for-oauth-client-secret`, `--dataverse-secret-manager-stored-oauth-client-secret`, `--dataverse-tenant-id`, `--endpoint-mode`, `--force`, `--forward-ssh-hostname`, `--forward-ssh-password`, `--forward-ssh-port`, `--forward-ssh-private-key`, `--forward-ssh-username`, `--labels`, `--mongodb-additional-options` (+72 more: `--help`)

### `delete`  ⚠️ write

Delete a Datastream connection profile.

```bash
gcloud datastream connection-profiles delete CONNECTION_PROFILE
gcloud datastream connection-profiles delete CONNECTION_PROFILE --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `describe`

Show details about a Datastream connection profile.

```bash
gcloud datastream connection-profiles describe CONNECTION_PROFILE
gcloud datastream connection-profiles describe my-connection-profile --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `discover`  ⚠️ write

Discover a Datastream connection profile.

```bash
gcloud datastream connection-profiles discover (--connection-profile-object-file) --location
gcloud datastream connection-profiles discover CONNECTION_PROFILE --location=us-central1 --connection-profile-name=some-cp --recursive=true
gcloud datastream connection-profiles discover CONNECTION_PROFILE --location=us-central1 --connection-profile-object-file=path/to/yaml/or/json/file
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--connection-profile-object-file`: Path to a YAML (or JSON) file containing the configuration for a connection…
- `--connection-profile-name`: ID of the connection_profile or fully qualified identifier for the…
- `--recursive`: (DEPRECATED) Whether to retrieve the full hierarchy of data objects (TRUE) or…

Flags: `--endpoint-mode`, `--full-hierarchy`, `--hierarchy-depth`, `--mysql-rdbms-file`, `--oracle-rdbms-file`, `--postgresql-rdbms-file`, `--recursive-depth`, `--sqlserver-rdbms-file`

### `list`

List Datastream connection profiles.

```bash
gcloud datastream connection-profiles list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Datastream connection profile.

```bash
gcloud datastream connection-profiles update CONNECTION_PROFILE --type
gcloud datastream connection-profiles update CONNECTION_PROFILE --location=us-central1 --type=oracle --oracle-password=fakepassword --oracle-username=fakeuser --display-name=my-profile --oracle-hostname=35.188.150.50 --oracle-port=1521 --database-service=ORCL --static-ip-connectivity
gcloud datastream connection-profiles update CONNECTION_PROFILE --location=us-central1 --type=mysql --mysql-password=fakepassword --mysql-username=fakeuser --display-name=my-profile --mysql-hostname=35.188.150.50 --mysql-port=3306 --static-ip-connectivity
```

- `--type`: Type can be MYSQL, ORACLE, POSTGRESQL, SQLSERVER, SALESFORCE, SPANNER,…
- `--location`: The Cloud location for the connection_profile. To set the `location`…
- `--oracle-password`: Password for the user that Datastream will be using to connect to the…
- `--oracle-username`: Username Datastream will use to connect to the database.
- `--display-name`: Friendly name for the connection profile.

Flags: `--bucket`, `--ca-certificate`, `--client-certificate`, `--client-key`, `--database-service`, `--dataverse-environment-url`, `--dataverse-oauth-client-id`, `--dataverse-oauth-client-secret`, `--dataverse-prompt-for-oauth-client-secret`, `--dataverse-secret-manager-stored-oauth-client-secret`, `--dataverse-tenant-id`, `--endpoint-mode`, `--force`, `--forward-ssh-hostname`, `--forward-ssh-password`, `--forward-ssh-port`, `--forward-ssh-private-key`, `--forward-ssh-username`, `--mongodb-additional-options`, `--mongodb-ca-certificate` (+73 more: `--help`)
