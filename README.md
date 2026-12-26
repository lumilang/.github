# lumilang/.github

The LumiLang organisation's shared GitHub files: the community files (CLA, CONTRIBUTING, SECURITY, LICENSE), the
organisation profile, shared actions under `actions/` and reusable workflows under `.github/workflows/`. Callers pin a
tag (`@v1.1.0`); a tag is never moved, a change is a new tag.

## Runner choice

A job runs on our self-hosted runners (the ARC sets `[self-hosted, lumilang]` and `[self-hosted, lumilang-esp32,
esp32]`) only when the code it runs is trusted, and on GitHub's `ubuntu-latest` otherwise. Trusted means the event is
`push`, `schedule`, `workflow_dispatch` or `merge_group`, or a pull request event whose head branch is in this same
repository. Everything else, above all a fork's pull request, but also a comment or an event the list does not name,
runs on GitHub's runners. `pull_request_target` never runs pull request code.

Every job that may use our runners carries this one expression, with its runner set as the last JSON array:

```yaml
runs-on: ${{ (contains(fromJSON('["push","schedule","workflow_dispatch","merge_group"]'), github.event_name) || (startsWith(github.event_name, 'pull_request') && github.event.pull_request.head.repo.full_name == github.repository)) && fromJSON('["self-hosted","lumilang"]') || 'ubuntu-latest' }}
```

A workflow with several jobs writes it once as a YAML anchor (`runs-on: &runner ${{ … }}`) and reuses it
(`runs-on: *runner`). The shared workflows here take the set as their `runs-on` input and apply the same gate.
lumilang-firmware generates its workflows and writes the expression from one place in its generator.

`actions/runner-choice` holds the rule: it evaluates every job's `runs-on` with GitHub's own expression library
(`@actions/expressions`) for a fork's pull request, a deleted fork, a fork's `pull_request_target`, a review, a comment,
`workflow_run` and an unknown event, and fails a job that would land on a self-hosted label or a runner group. It also
fails a caller pinned to a shared workflow older than v1.1.0, which ran every event on our runners. Each repository
runs it through the reusable workflow:

```yaml
jobs:
  runner-choice:
    uses: lumilang/.github/.github/workflows/runner-choice.yml@v1.1.0
```

This repository is public, and the organisation's runner group admits private repositories only, so its own test
jobs run on `ubuntu-latest` whatever the event.

## Public repositories

A public repository uses none of the sets above. The owner's own builds of it run on that repository's own pool,
`[self-hosted, public-pool]`; everyone else's run on GitHub. A repository that has such a pool calls `route.yml`, pinned
to a full commit SHA, and writes on each job:

```yaml
jobs:
  route:
    uses: lumilang/.github/.github/workflows/route.yml@<full commit SHA>
  test:
    needs: route
    if: ${{ !cancelled() }}
    runs-on: ${{ fromJSON(needs.route.outputs.runner || '"ubuntu-latest"') }}
```

The routing is convenience only, since a pull request can edit it. The pool refuses other people's jobs on the machine
and holds nothing they could take (private-devtools `runners/README.md`). A pool has no Docker and no sudo: a job that
needs either stays on `ubuntu-latest`.

### What a job needs on GitHub's runners

- Tools: `ubuntu-latest` carries Python, Node, git-lfs, build-essential and Docker. A job that installs packages uses
  `sudo` when it is not root. A job that needs ESP-IDF, QEMU or Mesa runs in the lab image as a `container:` on GitHub's
  runners; a fork can pull it only once the image is public, which is the owner's decision.
- Our runners' node state is optional: `/arc-cache` (pyenv, fetched sources), `/ccache` and the dind sidecar's MTU
  1280 may be absent. A job falls back to `$RUNNER_TEMP` or `$HOME` and never fails for their absence.

### Secrets

A fork's pull request gets no secret. A job that needs one (`LUMILANG_READ_TOKEN` for a private submodule or the
private register, a signing key) runs its public part first, then `actions/needs-secret` (the `submodules` action does
the same with its token): with the secret empty, the job fails with "needs a secret a fork does not get; runs after a
maintainer approves or on merge" in its summary. It never reports a pass it did not earn. A maintainer who has
reviewed the change pushes its head to a branch of this repository, where the run is trusted, or merges it.
