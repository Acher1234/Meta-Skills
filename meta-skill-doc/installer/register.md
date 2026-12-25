# Installer — register a skill

## `install.sh` (3 commands, shared cache/env only)

```bash
./install.sh fetch <git-url> [name]   # clone/pull → ~/.meta-skills/ext/<name>
./install.sh pip init [dir]           # shared venv + meta-skill-common + <dir> deps
./install.sh npm init [dir]           # <dir> node deps (shared skill dir)
```

Windows: same commands via `install.ps1`; interpreter `~/.meta-skills/.venv/Scripts/python.exe`.
The installer does **not** install skill deps: each skill runs `pip init .` / `npm init .` on first run.

## Resolve `SRC`

```bash
SRC=$(cd ~/.meta-skills && ./install.sh fetch <git-url> [name])   # external git skill
SRC=~/.meta-skills/<catalog Folder>                                # built-in, e.g. skills/mdm-antivirus/eset
# local: SRC is the given path.  <name> for DEST = basename of SRC (eset), never the category path
```

## Standard skill — TO COPY slice + library link

```bash
LIB_SKILL="$SRC/SKILL.md"; REG="$DEST/<name>/SKILL.md"; mkdir -p "$DEST/<name>"
sed -n '/^### TO COPY$/,/^##### END TO COPY$/p' "$LIB_SKILL" | sed '1d;$d' > /tmp/skill-slice.md
{
  awk '/^---$/{n++} {print} n==2{print ""; exit}' "$LIB_SKILL"   # frontmatter
  cat /tmp/skill-slice.md
  printf '\n---\n\n## Library reference\n\n'
  echo "Full commands, examples, and prerequisites — read from the shared library (updates on \`git pull\`):"
  printf '\n`%s`\n' "$LIB_SKILL"
} > "$REG"
# then substitute {IS_GLOBAL} {TYPE_OF_AI_TOOLS} {SKILL_PATH} {PROJECT_PATH} — see placeholders.md
```

Legacy skill without TO COPY markers → `cp "$LIB_SKILL" "$REG"` and substitute only.

## Meta-skill hub (`meta-{domain}/` + sub-skills)

One library `SKILL.md` holds two slices: `### TO COPY` (the hub, loads the env) and
`### TO COPY SUB-SKILL` (generic, reused for every sub-skill) + a catalog table
(`Sub-skill` | `{SUB_DOC}` | `{SUB_DESCRIPTION}`). Ask which sub-skills; always install the hub.

```bash
LIB=~/.meta-skills/skills/<category>/…/meta-{domain}; LIB_SKILL="$LIB/SKILL.md"
# 1. hub = standard skill above (frontmatter + TO COPY slice + library link) into $DEST/meta-{domain}/
[ -f "$DEST/meta-{domain}/.env" ] || cp "$LIB/.env.example" "$DEST/meta-{domain}/.env"
# 2. each chosen sub-skill <id> (row of the catalog): slice only, it has its own frontmatter
mkdir -p "$DEST/<id>"
sed -n '/^### TO COPY SUB-SKILL$/,/^##### END TO COPY SUB-SKILL$/p' "$LIB_SKILL" | sed '1d;$d' > "$DEST/<id>/SKILL.md"
# substitute {SUB_ID}=<id>, {SUB_DOC} / {SUB_DESCRIPTION} from the row, {META_SKILL_PATH}, {IS_GLOBAL}, {TYPE_OF_AI_TOOLS}
```

`{META_SKILL_PATH}` = the hub's `{SKILL_PATH}` value (same rule, `$DEST/meta-{domain}`): sub-skills
load the env through the hub, never their own `.env`. Hub without slices → stubs from
`~/.meta-skills/META_SKILL_TEMPLATE.md`.

## Copy map

| Source (`~/.meta-skills/…`)          | Registered (`$DEST/…`)                                                  |
| ------------------------------------ | ----------------------------------------------------------------------- |
| Standard skill → `### TO COPY` slice | `$DEST/<name>/SKILL.md` = frontmatter + slice + library link            |
| Meta-skill `meta-{domain}/SKILL.md`  | `$DEST/meta-{domain}/SKILL.md` = frontmatter + `TO COPY` slice + library link + local `.env` |
| Same file, catalog row `<id>`        | `$DEST/<id>/SKILL.md` = `TO COPY SUB-SKILL` slice, substituted          |
| `SKILL.md` (the installer)           | **Full copy**, global-only — `~/.meta-skills/INSTALL_PROMPT.md`         |
