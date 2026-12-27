<p align="center">
  <a href="https://lumilang.ai">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/lumilang/.github/main/profile/images/logo-dark.svg">
      <img src="https://raw.githubusercontent.com/lumilang/.github/main/profile/images/logo-light.svg" width="320" alt="LumiLang">
    </picture>
  </a>
</p>

<h1 align="center">LumiLang shared GitHub files</h1>

<p align="center">The workflows, actions and community files that every LumiLang repository uses.</p>

<p align="center"><a href="https://lumilang.ai">lumilang.ai</a> · <a href="https://lumilang.ai/docs/">Docs</a> · <a href="https://github.com/lumilang/lumilang-engine">Engine</a> · <a href="https://github.com/lumilang/lumilang-tools">Tools</a> · <a href="https://github.com/lumilang/lumilang-interfaces">Interfaces</a> · <a href="https://github.com/lumilang/lumilang-homeassistant">Home Assistant</a></p>

<p align="center">
  <a href="https://lumilang.ai/gallery/#aquarium"><img src="https://raw.githubusercontent.com/lumilang/.github/main/profile/images/screens/aquarium.webp" width="49%" alt="An aquarium with five orange fish at 24.6 degrees, with oxygen and pH beside them"></a>
  <a href="https://lumilang.ai/gallery/#camper"><img src="https://raw.githubusercontent.com/lumilang/.github/main/profile/images/screens/camper.webp" width="49%" alt="A camper van cut open by a lake, with its battery, its water and its warmth"></a>
</p>

<p align="center">Tap a picture to try that screen in your browser.</p>

## What this repository is

The LumiLang organisation's shared GitHub files: the community files (CLA, CONTRIBUTING, SECURITY, LICENSE), the
organisation profile, shared actions under `actions/` and reusable workflows under `.github/workflows/`. A tag is never
moved, a change is a new tag; callers pin the tag's full commit and name the tag in a comment.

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

The register check (`.github/workflows/register.yml`) is the exception: on a fork's pull request it holds the public
part of its rule, says in a notice what it left out, and passes. The merge queue runs the whole rule on the same change,
so its caller must run on `merge_group`, and `register / register` must be a required check there: until it is, a red run
in the queue does not stop the merge. Whoever queues a fork's change reads what it changes in `.github`, `.gitmodules`
and the submodule pins first, and that no pin goes back, because the queue runs them as trusted code.

## How the repositories fit together

A document says what a screen shows. The tools check it, the engine draws it, and a server such as the Home
Assistant integration sends it to a panel together with the values it shows.

| Repository | What it holds |
|---|---|
| [lumilang-engine](https://github.com/lumilang/lumilang-engine) | The LumiLang language and the engine that draws it. |
| [lumilang-tools](https://github.com/lumilang/lumilang-tools) | The document checker, the formatter and the editor support. |
| [lumilang-interfaces](https://github.com/lumilang/lumilang-interfaces) | The contracts the repositories share: requirements, ids and test vectors. |
| [lumilang-homeassistant](https://github.com/lumilang/lumilang-homeassistant) | LumiLang for Home Assistant: your devices on LumiLang screens. |
| [.github](https://github.com/lumilang/.github) | Shared workflows, the contributor agreement and the organisation profile. |

The engine, the tools and the Home Assistant integration each hold lumilang-interfaces as a submodule; the engine
also holds lumilang-tools. The [organisation page](https://github.com/lumilang) says what is
not public yet.

## Licence

AGPL-3.0-only, see [LICENSE](LICENSE). The licence does not grant the LumiLang name or logo.
