# namecheap — contacts

✋ = change: user approval first. Responses hold personal details: show only what is needed.

## `contacts_list` — saved contacts

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"contacts_list","arguments":{"take":100}}}' \
  | jq '.result.structuredContent // .'
```

Response:

```json
{"items":[{"contactId":"<ID>","name":"<NAME>","email":"<EMAIL>","organization":null}],"total":1}
```

## Other tools: same call, change `name` and `arguments`

Responses below come from Namecheap's docs, not from a real run.

| Tool | `arguments` | Response |
|------|-------------|----------|
| `contacts_get` | `{"contactId":"<ID>"}` | `{"contact":{"firstName":"…","email":"…",…}}` |
| `contacts_save` ✋ | `{"firstName":"…","lastName":"…","email":"…","address1":"…","city":"…","country":"US","phone":"+1.2025551234"}` | `{"contactId":"<ID>"}` |
| `domain_set_contacts` ✋ | `{"domainName":"<DOMAIN>","registrant":{"contactId":"<ID>"}}` | Read back with `domains_list` |

- `contacts_save` also takes `organization`, `address2`, `stateProvince`, `postalCode`, `phoneExt`, `fax`.
- `domain_set_contacts` also takes `admin`, `tech`, `billing`. Changing the owner can lock transfers for
  60 days: tell the user first.
