# Rollback Evidence

## Git-based rollback procedure

This repository uses Git so a previous working version can be restored safely.

### Create a release tag

```bash
git add .
git commit -m "Add grade calculator project"
git tag v1.0.0
git push origin main --tags
```

### Create a later version

```bash
git add .
git commit -m "Update grade calculator"
git tag v1.1.0
git push origin main --tags
```

### Roll back to the previous stable version

```bash
git checkout v1.0.0
```

For a deployment branch, the previous stable commit can also be restored with:

```bash
git revert <bad-commit-sha>
git push origin main
```

## Evidence included

- Version tag example: `v1.0.0`
- Previous-version checkout command
- Git revert command
- Deployment configuration files

After pushing to GitHub, the commit history and tags can be used as the
actual rollback evidence.
