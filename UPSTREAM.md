# Upstream pin

| Field | Value |
|---|---|
| Repo | https://github.com/mvanhorn/last30days-skill |
| Skill version | 4.9.0 |
| Commit | 7b4eb89f74979945734c6c8601ef25f78e5ce476 (2026-12-07) |
| License | MIT (`.claude/skills/last30days/LICENSE-upstream`) |
| Local changes | `assets/` (demo media, 14 MB) removed. No code changes. |

## Update procedure

```bash
git clone --depth 1 https://github.com/mvanhorn/last30days-skill /tmp/l30
rm -rf .claude/skills/last30days
cp -r /tmp/l30/skills/last30days .claude/skills/
rm -rf .claude/skills/last30days/assets
cp /tmp/l30/LICENSE .claude/skills/last30days/LICENSE-upstream
python3 .claude/skills/last30days/scripts/last30days.py "test topic" --mock --emit=compact   # must render a report
# then a live run: /last30days <topic> --quick
```

Update this file's commit and version, then commit.
