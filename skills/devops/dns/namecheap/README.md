# namecheap

Manage Namecheap domains and DNS from an AI agent or a terminal, through Namecheap's official MCP
server. Sign in with a browser: no API key, no IP whitelist.

```bash
export CURRENT_SKILL_DIRECTORY="$PWD/.claude/skills/namecheap"
cd ~/.meta-skills/skills/devops/dns/namecheap
~/.meta-skills/install.sh pip init .
python scripts/cli.py auth login
python scripts/cli.py domain list
python scripts/cli.py dns list example.com
```

Changes are printed, not sent, until you add `--yes`.
