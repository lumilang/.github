# How LumiLang CI runs

[Back to the README](../README.md)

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
A repository that generates its workflows writes the expression from one place in its generator.

`actions/runner-choice` holds the rule: it evaluates every job's `runs-on` with GitHub's own expression library
(`@actions/expressions`) for a fork's pull request, a deleted fork, a fork's `pull_request_target`, a review, a comment,
`workflow_run` and an unknown event, and fails a job that would land on a self-hosted label or a runner group. It also
fails a caller pinned to a shared workflow older than v1.1.0, which ran every event on our runners. Each repository
runs it through the reusable workflow:

```yaml
jobs:
  runner-choice:
    uses: lumilang/.github/.github/workflows/runner-choice.yml@5a7011e8d0c29d446c98316bd930885569cbb8fb # v1.1.0
```

This repository is public, and the organisation's runner group admits private repositories only, so its own test
jobs run on `ubuntu-latest` whatever the event.

## What a job needs on GitHub's runners

- Tools: `ubuntu-latest` carries Python, Node, git-lfs, build-essential and Docker. A job that installs packages uses
  `sudo` when it is not root. A job that needs ESP-IDF, QEMU or Mesa runs in the lab image as a `container:` on GitHub's
  runners; a fork can pull it only if the image is public.
- Our runners' node state is optional: `/arc-cache` (pyenv, fetched sources), `/ccache` and the dind sidecar's MTU
  1280 may be absent. A job falls back to `$RUNNER_TEMP` or `$HOME` and never fails for their absence.

## Secrets

A fork's pull request gets no secret. A job that needs one (`LUMILANG_READ_TOKEN` for a private submodule or the
private register, a signing key) runs its public part first, then `actions/needs-secret` (the `submodules` action does
the same with its token): with the secret empty, the job fails with "needs a secret a fork does not get; runs after a
maintainer approves or on merge" in its summary. It never reports a pass it did not earn. A maintainer who has
reviewed the change pushes its head to a branch of this repository, where the run is trusted, or merges it.

The register check (`.github/workflows/register.yml`) is the exception: on a fork's pull request it holds the public
part of its rule, says in a notice what it left out, and passes. The merge queue runs the whole rule on the same change,
so its caller must run on `merge_group`, and `register / register` must be a required check there: until it is, a red run
in the queue does not stop the merge. Whoever queues a fork's change reads what it changes in `.github`, `.gitmodules`
and the submodule pins first, and that no pin goes back, because the queue runs them as trusted code.
