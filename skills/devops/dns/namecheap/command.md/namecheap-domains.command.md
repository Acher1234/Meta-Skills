# namecheap — domains and nameservers

✋ = change: user approval first.

## `domains_list` — my domains

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"domains_list","arguments":{"take":100,"skip":0,"orderBy":["expirationDate"]}}}' \
  | jq '.result.structuredContent // .'
```

`orderBy` (a list): `name`, `unicodeName`, `registrationDate`, `expirationDate`; prefix `-` = descending. `take` max 100.

Response:

```json
{"items":[{"name":"<DOMAIN>","isPremium":false,"autoRenew":true,
  "registrationDate":"2026-01-01T00:00:00.000Z","expirationDate":"2027-01-01T00:00:00.000Z",
  "lifecycleStatus":"registered","suspensions":[],"privacyProtection":{"level":"high","contactForm":false},
  "nameservers":{"provider":"basic","hosts":[]}, …}],"total":1}
```

**One domain:** arguments `{"domain":"<DOMAIN>"}`. Also fills `nameservers.hosts` and `contactDetails` (the
owner's personal details: do not repeat them needlessly). `autoRenew` can be `null` here; trust the list.
Not owned: `{"items":[],"total":0,"note":"This domain is not in this account."}`

## `domains_check_availability` — free? price?

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"domains_check_availability","arguments":{"domains":["<DOMAIN_1>","<DOMAIN_2>"]}}}' \
  | jq '.result.structuredContent // .'
```

Max 20 names.

Response:

```json
{"results":[
  {"domain":"<DOMAIN_1>","result":"taken","premiumPricing":[]},
  {"domain":"<DOMAIN_2>","result":"available","premiumPricing":[],
   "price":{"currency":"USD","amount":11.18,"isPremium":false,"pricedYears":1,"pricePerYear":11.18,"icannFee":0.2},
   "minRegisterPeriodInYears":1,"maxRegisterPeriodInYears":10}]}
```

## `domain_purchase_link` ✋ — checkout link

Charges nothing: the user pays on namecheap.com. `autoRenew` is optional (default on).

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"domain_purchase_link","arguments":{"domain":"<DOMAIN>","autoRenew":true}}}' \
  | jq '.result.structuredContent // .'
```

Response (from Namecheap's docs, not run): `consentUrl`, single use, to give to the user.
Then confirm with `domains_list` on the domain, and always before giving a second link (double payment).

## `domain_set_nameservers` ✋ — moves all the domain's traffic

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"domain_set_nameservers","arguments":{"domainName":"<DOMAIN>","provider":"custom","hosts":["<NS1>","<NS2>"]}}}' \
  | jq '.result.structuredContent // .'
```

2 to 12 hosts. Back to Namecheap DNS: `{"domainName":"<DOMAIN>","provider":"basic"}` (no `hosts`).

Response (from Namecheap's docs, not run): `{"provider":"custom","hosts":["<NS1>","<NS2>"]}`, plus
`"note":"Already set; nothing changed."` when it was already so.
