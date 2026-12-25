# Profile terminal

The profile README itself is the terminal-style interface. Each command is a native GitHub disclosure. No recording-style preview or external site is required to interact with those controls. The deployed web shell is optional for users who prefer typing. The star charts query the four selected public repositories.

## Refresh detailed metrics

The primary terminal metric card is refreshed by the repository's public-data job using GitHub's REST API, without a personal access token. The checked-in values are a verified snapshot (2026-12-25); if refresh fails the prior dated card remains. Detailed optional metrics use [lowlighter/metrics v3.34](https://github.com/lowlighter/metrics/releases/tag/v3.34) to replace it with generated statistics.

1. In GitHub's personal access token settings, create a **classic token with no selected scopes**, for use with public data only. Set an expiration. Never share the value in chat, a README or a commit.
2. In this profile repository's Settings → Secrets and variables → Actions, create a repository secret named `METRICS_TOKEN`.
3. After merging this change into main, open Actions → Refresh public profile metrics → Run workflow. Inspect the run and generated SVG. The scheduled refresh is daily at 07:45 IST.
4. If GitHub blocks a specific plugin with the public-only token, disable that plugin rather than granting private-repository access. Renew the token when it expires.

The workflow intentionally skips when the secret is missing; the dated snapshot remains visible. It never runs on pull requests. GitHub-generated bot commits update only the metrics asset. No private information is intended for display.

## Interactive terminal

To enable the command-input website, use repository Settings → Pages → Deploy from a branch → terminal-site /docs. This dedicated branch can be published before merging the README PR; it should remain the Pages source. GitHub Pages is required for visitors to type commands from the profile. Once deployed the link is https://devhemanthac-commits.github.io/devhemanthac-commits/. Locally, open `docs/index.html` using a simple static server, e.g. `python -m http.server 8000 --directory docs`.

The terminal is a read-only interactive interface. Commands are whitelisted and cannot run OS commands. Live metrics query GitHub’s public REST and public search APIs without credentials. If rate-limited, it uses clearly dated verified snapshots only where available. The starred repository and language breakdowns are explicitly scoped to the four featured projects.

## Credits

- [github-stats-terminal-style](https://github.com/yogeshwaran01/github-stats-terminal-style) — terminal stats embed
- [readme-ascii](https://github.com/ajmeese7/readme-ascii) — compact ASCII banner design inspiration; original SVG drawn for this profile
- [lowlighter/metrics](https://github.com/lowlighter/metrics) — daily metrics generation
- [Hyperweave](https://github.com/InnerAura/hyperweave) — star history charts
