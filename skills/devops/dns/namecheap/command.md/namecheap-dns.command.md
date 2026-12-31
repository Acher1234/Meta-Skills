# namecheap — DNS records

✋ = change: user approval first.

## `dns_records_get` — list

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"dns_records_get","arguments":{"domainName":"<DOMAIN>","take":500}}}' \
  | jq '.result.structuredContent // .'
```

Response:

```json
{"items":[{"type":"A","name":"@","address":"192.0.2.1","ttl":1799},
          {"type":"CNAME","name":"www","cname":"<TARGET>.","ttl":1800}],
 "total":3,"omittedRecords":[{"type":"URL","name":"@"}]}
```

`omittedRecords`: URL redirects (`URL`, `URL301`, `FRAME`), manageable only in the dashboard.
"The domain does not use Namecheap DNS": the records are managed at its nameservers' provider.

## `dns_records_save` ✋ — add

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"dns_records_save","arguments":{"domainName":"<DOMAIN>","records":[{"type":"A","name":"<HOST>","address":"<IP>","ttl":1800}]}}}' \
  | jq '.result.structuredContent // .'
```

Response: `{"saved":1}`

It **adds** records or updates a TTL; it never replaces a value or the zone. To change a value: list, save the
new record, delete the old one. A CNAME cannot coexist with another record of the same name: delete first,
save, and restore the old one if the save fails.

## `dns_records_delete` ✋ — cannot be undone

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"dns_records_delete","arguments":{"domainName":"<DOMAIN>","records":[{"type":"A","name":"<HOST>","address":"<IP>"}]}}}' \
  | jq '.result.structuredContent // .'
```

Response: `{"deleted":1}`, plus `"notFound":[…]` for records that did not match.

Copy the exact records from `dns_records_get`, without `ttl` and `group`. With several MX on the same
`exchange`, only one is removed: list again after.

## Record fields

Always `type` and `name` (`@` = the domain itself, `*` = wildcard, otherwise the host without the domain).
Optional `ttl`: 60–3600.

| Type | Fields |
|------|--------|
| `A`, `AAAA` | `address` |
| `CNAME` | `cname` |
| `ALIAS` | `aliasName` |
| `NS` | `nameserver` |
| `PTR` | `pointer` |
| `TXT` | `value` (case-sensitive) |
| `MX` | `exchange`, `preference` |
| `CAA` | `flag` (0 / 128), `tag` (`issue`, `issuewild`, `iodef`), `value` |
| `SRV` | `service` (`_sip`), `protocol` (`_tcp`), `priority`, `weight`, `port`, `target` |

`TLSA`, `HTTPS`, `SVCB`: see the schema (`catalog_discover`).

**MX** is refused unless Mail Settings = Custom MX in the dashboard (Advanced DNS). That switch stops Email
Forwarding / Private Email / Gmail setups, so the user decides.
