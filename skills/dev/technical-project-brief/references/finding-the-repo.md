# Finding the repo behind a fuzzy project name

Use when the project token in the request matches no local clone, no GitHub repo name, and no session history. Goal: identify the repo from technical signatures, confirm it with a grep, and never write the brief against a guess.

## 1. Local first

```bash
ls ~/repos
find ~ -maxdepth 4 -iname "*<token>*" 2>/dev/null | grep -v node_modules
grep -rli "<token>" ~ --include="*.md" --include="*.json" --include="*.txt" 2>/dev/null | grep -v node_modules | head -30
```

Clones under `~/repos` are usually current and cost nothing to read, which beats the API.

## 2. Session history

`session_search(query="<token>")`. An empty result is normal for a project the user built outside chat, and is not evidence the project does not exist.

## 3. The account's repo list, including private

Public only:

```bash
curl -s "https://api.github.com/users/<user>/repos?per_page=100&sort=updated" \
 | python3 -c "import sys,json;[print(('PRIV' if r['private'] else 'pub '),r['name'],'|',(r.get('description') or '')[:100],'|',r['pushed_at']) for r in json.load(sys.stdin)]"
```

With a token (needed once the project is private). Export it rather than pasting it into a command line that lands in shell history:

```bash
# GITHUB_TOKEN comes from your environment, see .env.example
curl -s -H "Authorization: Bearer $GITHUB_TOKEN" \
 "https://api.github.com/user/repos?per_page=100&affiliation=owner&sort=updated" \
 | python3 -c "import sys,json;d=json.load(sys.stdin);print(d) if isinstance(d,dict) else [print(('PRIV' if r['private'] else 'pub '),r['name'],'|',(r.get('description') or '')[:100],'|',r['pushed_at']) for r in d]"
```

Never echo the token into chat or a file. Keep it in `GITHUB_TOKEN`, and fail loudly if it is empty rather than falling back to an unauthenticated call that silently hides private repos.

## 4. Signature matching

Score candidates by how many of the user's own words appear in the repo, not by name similarity. Names get abbreviated and misheard; stacks do not.

| User said | Looks for in the repo |
|---|---|
| "the proofs", "leans roles" | `spec/**/*.lean`, `docs/PROOFS.md`, `theorem` in the spec |
| "the SQL skipping things" | a read path that bypasses the query layer, `docs/*.md` mention of SQL vs native, `MINA_FORCE_SQL` style fallback env vars |
| "the roles" | `inductive Role`, role codes in generated headers, JWT claim names |
| "the twin", "splats" | `.ply`, Gaussian splat assets, navmesh or collision export |
| "the receipts" | per-claim evidence files, `SHA256SUMS`, result JSONL |

Confirm with two independent hits before writing, for example:

```bash
cd ~/repos/<candidate>
grep -rn "inductive Role" spec/ | head
grep -rn -i "skip" docs/*.md | head
```

One hit can be coincidence; two hits in the areas the user named is identification.

## 5. Handover line

Open the brief with a single line, for example "Read this as Mina (the only repo of yours with Lean 4, proofs, roles and a SQL-skipping sync path)", and close with one sentence offering to redo it if another project was meant. That keeps the deliverable useful immediately and makes the assumption cheap to correct.
