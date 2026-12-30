# namecheap — DNS records

`--records` takes one JSON record, a list, `@file.json`, or `-` (stdin).

```bash
python scripts/cli.py dns save example.com --records '{"type":"A","name":"www","address":"192.0.2.1","ttl":1800}'
```

Every record: `type`, `name` (host without the domain; `@` = apex, `*` = wildcard), optional `ttl` (60–3600, save only).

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

`TLSA`, `HTTPS`, `SVCB`: get the fields with `discover dns_records_save`.

## Behaviour

- **Save adds** records or updates a TTL; it does not replace the zone or an existing value.
  To change a value: `dns list`, save the new record, delete the old one. When both cannot coexist
  (CNAME), delete first: tell the user about the short gap.
- **Delete** needs exact records: copy them from `dns list`. Missing ones come back in `notFound`.
  With several MX on the same `exchange`, only one is removed; list again after.
- **MX** is refused unless Mail Settings = Custom MX in the dashboard (Advanced DNS). Switching stops
  Email Forwarding / Private Email / Gmail setups, so the user decides. `--force` does not bypass it.
- **URL redirects** (`URL`, `URL301`, `FRAME`) appear only in `omittedRecords`: dashboard only.
- "The domain does not use Namecheap DNS": its records are managed at its nameservers' provider.
