# `gws gmail users messages import`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `import`  ⚠️ write

Imports a message into only this user's mailbox, with standard email delivery scanning and classification similar to receiving via SMTP. This method doesn't perform SPF checks, so it might not work for some spam messages, such as those attempting to perform domain spoofing. This method does not send a message. Note that the maximum size of the message is 150 MB.

```bash
gws gmail users messages import --params '{"userId": "me"}' --json '{"raw":"…","labelIds":["…"],"payload":{"mimeType":"…","filename":"…"},"snippet":"…"}' [--upload FILE]
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `deleted` | boolean |  | Mark the email as permanently deleted (not TRASH) and only visible in Google Vault to a Vault administrator. Default `false`. |
| `internalDateSource` | string |  | Source for Gmail's internal date of the message. One of: `receivedTime`, `dateHeader`. Default `dateHeader`. |
| `neverMarkSpam` | boolean |  | Ignore the Gmail spam classifier decision and never mark this email as SPAM in the mailbox. Default `false`. |
| `processForCalendar` | boolean |  | Process calendar invites in the email and add any extracted meetings to the Google Calendar for this user. Default `false`. |
