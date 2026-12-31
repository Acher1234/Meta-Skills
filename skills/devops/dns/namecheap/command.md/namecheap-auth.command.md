# namecheap — sign in

OAuth with a browser. Files, all in `$CURRENT_SKILL_DIRECTORY`: `namecheap_token.json` (refresh token),
`namecheap_header.txt` (header for curl), `namecheap_oauth_pending.json` (during sign-in only).

## 1. Start: get the link

For read access only, use `S="openid offline_access $H.read"`.

```bash
# start
umask 077; cd "$CURRENT_SKILL_DIRECTORY" || exit 1
H=connector-mcp.namecheap.com; R=http://127.0.0.1:8976/callback
S="openid offline_access $H $H.read $H.write"
CID=$(jq -n --arg r "$R" --arg s "$S" '{client_name:"Meta-Skills CLI",redirect_uris:[$r],grant_types:["authorization_code","refresh_token"],response_types:["code"],token_endpoint_auth_method:"none",scope:$s}' \
  | curl -sS --fail-with-body "https://$H/register" -H 'Content-Type: application/json' -d @- | jq -r '.client_id // empty')
[ -n "$CID" ] || { echo "registration failed"; exit 1; }
V=$(openssl rand -hex 48); ST=$(openssl rand -hex 16)
C=$(printf %s "$V" | openssl dgst -sha256 -binary | openssl base64 -A | tr '+/' '-_' | tr -d '=')
jq -n --arg c "$CID" --arg v "$V" --arg st "$ST" --arg r "$R" --arg res "https://$H/" \
  '{client_id:$c,verifier:$v,state:$st,redirect_uri:$r,resource:$res}' > namecheap_oauth_pending.json
jq -r --arg s "$S" --arg c "$C" '"https://www.namecheap.com/connect/authorize?response_type=code&code_challenge_method=S256&client_id=\(.client_id|@uri)&redirect_uri=\(.redirect_uri|@uri)&scope=\($s|@uri)&state=\(.state)&code_challenge=\($c)&resource=\(.resource|@uri)"' namecheap_oauth_pending.json
```

Response: `https://www.namecheap.com/connect/authorize?response_type=code&…`

Give the link to the user. They sign in, approve, and land on a page that **does not load**: normal.
They paste its full address back: `http://127.0.0.1:8976/callback?code=<CODE>&state=<STATE>&…`

## 2. Finish: exchange the code

Quickly: the code expires and works once. Replace `<REDIRECT_URL>`.

```bash
# finish
umask 077; cd "$CURRENT_SKILL_DIRECTORY" || exit 1
U='<REDIRECT_URL>'
CODE=$(printf %s "$U" | sed -n 's/.*[?&]code=\([^&#]*\).*/\1/p'); ST=$(printf %s "$U" | sed -n 's/.*[?&]state=\([^&#]*\).*/\1/p')
[ -n "$CODE" ] && [ "$ST" = "$(jq -r .state namecheap_oauth_pending.json)" ] || { echo "wrong URL or old sign-in: start again"; exit 1; }
jq -r --arg code "$CODE" '"grant_type=authorization_code&code=\($code)&client_id=\(.client_id|@uri)&code_verifier=\(.verifier)&redirect_uri=\(.redirect_uri|@uri)&resource=\(.resource|@uri)"' namecheap_oauth_pending.json \
  | curl -sS --fail-with-body https://auth.namecheap.com/connect/token -d @- -o namecheap_new.json \
  && jq -s '{client_id:.[0].client_id,resource:.[0].resource} + .[1]' namecheap_oauth_pending.json namecheap_new.json > namecheap_token.json \
  && jq -r '"Authorization: Bearer \(.access_token)"' namecheap_token.json > namecheap_header.txt \
  && rm namecheap_oauth_pending.json && echo "signed in" || jq -c '{error,error_description}' namecheap_new.json
rm -f namecheap_new.json
```

Response: `signed in`, or `{"error":"invalid_grant","error_description":null}` (code expired or already used: start again).

## Refresh (every 20 minutes, no user action)

Do not run two at once: Namecheap may replace the refresh token each time.

```bash
# refresh
umask 077; cd "$CURRENT_SKILL_DIRECTORY" || exit 1
jq -r '"grant_type=refresh_token&client_id=\(.client_id|@uri)&resource=\(.resource|@uri)&refresh_token=\(.refresh_token|@uri)"' namecheap_token.json \
  | curl -sS --fail-with-body https://auth.namecheap.com/connect/token -d @- -o namecheap_new.json \
  && jq -s '.[0] + .[1]' namecheap_token.json namecheap_new.json > namecheap_token.tmp.json \
  && mv namecheap_token.tmp.json namecheap_token.json \
  && jq -r '"Authorization: Bearer \(.access_token)"' namecheap_token.json > namecheap_header.txt \
  && echo refreshed || jq -c '{error,error_description}' namecheap_new.json
rm -f namecheap_new.json
```

Response: `refreshed`, or `{"error":"invalid_grant",…}` (session over: sign in again).

What Namecheap answers to both token calls (kept in the file, not printed):

```json
{"access_token":"<TOKEN>","refresh_token":"<TOKEN>","expires_in":1200,"token_type":"Bearer","scope":"…"}
```

## Sign out

`rm -f "$CURRENT_SKILL_DIRECTORY"/namecheap_{token.json,header.txt,oauth_pending.json}` — deletes the local
tokens only; access is not revoked at Namecheap.
