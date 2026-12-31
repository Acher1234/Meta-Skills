# `gcloud auth enterprise-certificate-config create`

Create enterprise certificate configurations. Back to [index](index.md).

### `linux`  ⚠️ write

Create an enterprise-certificate configuration file for Linux.

```bash
gcloud auth enterprise-certificate-config create linux --label --module --slot
gcloud auth enterprise-certificate-config create linux --module=$PATH_TO_PKCS11_MODULE --slot=$PKCS11_SLOT_ID --label=$PKCS11_OBJECT_LABEL --user-pin=$PKCS11_USER_PIN
```

- `--module`: The full file path to the PKCS #11 module.
- `--slot`: The PKCS #11 slot containing the target credentials.
- `--label`: The PKCS #11 label for the target credentials. The certificate, public key,…
- `--user-pin`: The user pin used to login to the PKCS #11 module. If there is no user pin…

Flags: `--ecp`, `--ecp-client`, `--ecp-http-proxy`, `--output-file`

### `macos`  ⚠️ write

Create an enterprise-certificate configuration file for MacOS.

```bash
gcloud auth enterprise-certificate-config create macos --issuer
gcloud auth enterprise-certificate-config create macos --issuer=$CERT_ISSUER
```

- `--issuer`: The certificate issuer.

Flags: `--ecp`, `--ecp-client`, `--ecp-http-proxy`, `--keychain-type`, `--output-file`

### `windows`  ⚠️ write

Create an enterprise-certificate configuration file for Windows.

```bash
gcloud auth enterprise-certificate-config create windows --issuer --provider --store
gcloud auth enterprise-certificate-config create windows --issuer=$CERT_ISSUER --store=$STORE --provider=$PROVIDER
```

- `--issuer`: The certificate issuer.
- `--store`: The Windows secure store.
- `--provider`: The Windows secure store provider.

Flags: `--ecp`, `--ecp-client`, `--ecp-http-proxy`, `--output-file`
