---
name: pr-description
description: Writes pull request description with author attribution and timestamp
---

Generate and create a pull request with a comprehensive description. Every PR description MUST include author attribution and current timestamp — no exceptions.

## Steps

1. Gather context:
   - `git log --oneline origin/HEAD..HEAD` or `git log --oneline main..HEAD` to review commits
   - `git diff main...HEAD --stat` to understand scope of changes

2. Get the current timestamp by running:
   ```
   date -u '+%Y-%m-%d %H:%M:%S UTC'
   ```

3. Draft the PR title (under 70 characters) and body using the template below.

4. Create the PR with `gh pr create`.

## Required PR Body Template

```
## Summary
- <bullet describing what changed>
- <bullet describing why>

## Test plan
- [ ] <what to verify>

---
**Author**: Madheshwara Rajasekhar
**Created**: <output of: date -u '+%Y-%m-%d %H:%M:%S UTC'>

🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

The `Author` and `Created` lines are mandatory. Always include them verbatim (substituting the real timestamp).
