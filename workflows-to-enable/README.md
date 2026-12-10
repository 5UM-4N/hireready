# Workflows to enable

GitHub doesn't let apps create files in `.github/workflows/`, so these are parked here. Move each one once:

1. Open the file on github.com and click ✏️ (Edit).
2. Click at the very start of the file-name box and press **Backspace until the path shows only `hireready /`**.
3. Type `.github/workflows/` before the file name, so the path reads `hireready / .github / workflows / ci.yml`.
4. **Commit changes**.

| File | What it does |
|---|---|
| `ci.yml` | Lint + tests on Python 3.10–3.13 (Linux) plus Windows and macOS, and a package build |
| `codeql.yml` | GitHub CodeQL security scan on every PR and weekly |
| `publish.yml` | Publishes to PyPI when you publish a GitHub Release (trusted publishing, no token) |

Delete this folder afterwards.
