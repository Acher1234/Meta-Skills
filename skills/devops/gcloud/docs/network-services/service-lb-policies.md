# `gcloud network-services service-lb-policies`

Manage Network Services ServiceLbPolicies. Back to [index](index.md).

### `create`  ⚠️ write

Create a service LB policy.

```bash
gcloud network-services service-lb-policies create SERVICE_LB_POLICY
gcloud network-services service-lb-policies create my-service-lb-policy --load-balancing-algorithm=waterfall-by-region --location="global"
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--load-balancing-algorithm`: The global load balancing algorithm to be used. _LOAD_BALANCING_ALGORITHM_…

Flags: `--async`, `--auto-capacity-drain`, `--description`, `--failover-health-threshold`, `--isolation-config-granularity`, `--isolation-config-mode`

### `delete`  ⚠️ write

Delete service LB policy.

```bash
gcloud network-services service-lb-policies delete SERVICE_LB_POLICY
gcloud network-services service-lb-policies delete my-service-lb-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a service LB policy.

```bash
gcloud network-services service-lb-policies describe SERVICE_LB_POLICY
gcloud network-services service-lb-policies describe my-service-lb-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export service LB policy.

```bash
gcloud network-services service-lb-policies export SERVICE_LB_POLICY
gcloud network-services service-lb-policies export my-service-lb-policy --destination=my-service-lb-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import service LB policy.

```bash
gcloud network-services service-lb-policies import SERVICE_LB_POLICY
gcloud network-services service-lb-policies import my-service-lb-policy --source=my-service-lb-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List ServiceLbPolicies.

```bash
gcloud network-services service-lb-policies list --location
gcloud network-services service-lb-policies list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a service LB policy.

```bash
gcloud network-services service-lb-policies update SERVICE_LB_POLICY
gcloud network-services service-lb-policies update my-service-lb-policy --load-balancing-algorithm=waterfall-by-zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--load-balancing-algorithm`: The global load balancing algorithm to be used. _LOAD_BALANCING_ALGORITHM_…

Flags: `--async`, `--auto-capacity-drain`, `--description`, `--failover-health-threshold`, `--isolation-config-granularity`, `--isolation-config-mode`
