# Profile design and metrics

This profile is organized as a creative collection of personal, project, toolkit, open-source and activity blocks. It uses entirely original artwork and GitHub-native Markdown/HTML.

## Daily public activity card

The repository workflow queries the public GitHub REST API with its built-in workflow token and refreshes `assets/profile-activity.svg`. It uses public profile fields and public-only search queries, retains the previous dated card if retrieval fails, and commits only the generated SVG.

Run **Actions → Refresh public profile metrics → Run workflow** for a manual refresh. The scheduled refresh is daily at 07:45 IST. No personal access token is required for this public card.

## Optional detailed Metrics generator

The existing workflow also supports [lowlighter/metrics v3.34](https://github.com/lowlighter/metrics/releases/tag/v3.34) to create an optional detailed asset. To enable that separate card, create a classic token with **no selected scopes**, with an expiration, and add it as repository Actions secret `METRICS_TOKEN`. Never paste a token into a chat, README or commit. If a plugin requires private access, disable the plugin rather than granting private-repository scopes.

## Credits

- [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme) — layout and creative profile inspiration.
- [Shields](https://shields.io/) — technology badges.
- [Hyperweave](https://github.com/InnerAura/hyperweave) — project star history.
- [lowlighter/metrics](https://github.com/lowlighter/metrics) — optional detailed metrics.
