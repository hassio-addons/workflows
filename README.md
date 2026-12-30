# Home Assistant Community App: GitHub Action Workflows

[![License][license-shield]](LICENSE.md)
[![GitHub Actions][github-actions-shield]][github-actions]
![Project Maintenance][maintenance-shield]
[![GitHub Activity][commits-shield]][commits]

[![Discord][discord-shield]][discord]

[![Sponsor Frenck via GitHub Sponsors][github-sponsors-shield]][github-sponsors]

[![Support Frenck on Patreon][patreon-shield]][patreon]

GitHub Actions Workflows for the Home Assistant Community Apps

## About

This repository contains GitHub Actions Workflows that are shared across
the other Home Assistant Community Apps repositories.

It allows us to maintain all our workflows in a single place and reuse
them across the Home Assistant Community Apps organization.

While these workflows are public, they are subjected to change and not
versioned in terms of releases. Using them from this repository directly for
other project is possible, but not recommended for that reason.

## Signed images

All images we publish are signed with [Cosign][cosign]. To check that an image
really came from us, verify it against the repository of the app. For example,
for the SSH app:

```bash
cosign verify ghcr.io/hassio-addons/ssh:edge \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --certificate-identity-regexp '^https://github\.com/hassio-addons/workflows/' \
  --certificate-github-workflow-repository hassio-addons/app-ssh
```

Workflows that call `app-deploy.yaml` or `base-deploy.yaml` need the
`id-token: write` permission for this.

## Changelog & Releases

Unlike all other projects provided by the Home Assistant Community Apps
project, this repository isn't versioned (in terms of releases).

If you want to see what has changed, please see the commit history of the
main branch: <https://github.com/hassio-addons/workflows/commits/main>

## Support

Got questions?

You have several options to get them answered:

- The [Home Assistant Community Apps Discord chat server][discord] for app
  support and feature requests.
- The [Home Assistant Discord Chat Server][discord-ha] for general Home
  Assistant discussions and questions.
- The Home Assistant [Community Forum][forum].
- Join the [Reddit subreddit][reddit] in [/r/homeassistant][reddit]

You could also [open an issue here][issue] GitHub.

## Contributing

This is an active open-source project. We are always open to people who want to
use the code or contribute to it.

We've set up a separate document for our
[contribution guidelines](CONTRIBUTING.md).

Thank you for being involved! :heart_eyes:

## Authors & contributors

The original setup of this repository is by [Franck Nijhof][frenck].

For a full list of all authors and contributors,
check [the contributor's page][contributors].

## We have got some Home Assistant apps for you

Want some more functionality to your Home Assistant instance?

We have created multiple apps for Home Assistant. For a full list, check out
our [GitHub Repository][repository].

## License

MIT License

Copyright (c) 2021-2026 Franck Nijhof

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

[commits-shield]: https://img.shields.io/github/commit-activity/y/hassio-addons/workflows.svg
[commits]: https://github.com/hassio-addons/workflows/commits/main
[contributors]: https://github.com/hassio-addons/workflows/graphs/contributors
[cosign]: https://docs.sigstore.dev/cosign/
[discord-ha]: https://discord.gg/c5DvZ4e
[discord-shield]: https://img.shields.io/discord/478094546522079232.svg
[discord]: https://discord.me/hassioaddons
[forum-shield]: https://img.shields.io/badge/community-forum-brightgreen.svg
[forum]: https://community.home-assistant.io/?u=frenck
[frenck]: https://github.com/frenck
[github-actions-shield]: https://github.com/hassio-addons/workflows/actions/workflows/workflows-ci.yaml/badge.svg
[github-actions]: https://github.com/hassio-addons/workflows/actions/workflows/workflows-ci.yaml
[github-sponsors-shield]: https://frenck.dev/wp-content/uploads/2019/12/github_sponsor.png
[github-sponsors]: https://github.com/sponsors/frenck
[issue]: https://github.com/hassio-addons/workflows/issues
[license-shield]: https://img.shields.io/github/license/hassio-addons/workflows.svg
[maintenance-shield]: https://img.shields.io/maintenance/yes/2026.svg
[patreon-shield]: https://frenck.dev/wp-content/uploads/2019/12/patreon.png
[patreon]: https://www.patreon.com/frenck
[reddit]: https://reddit.com/r/homeassistant
[repository]: https://github.com/hassio-addons/repository
