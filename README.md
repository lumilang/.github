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

<p align="center"><a href="https://lumilang.ai">lumilang.ai</a> · <a href="https://lumilang.ai/docs/">Docs</a> · <a href="https://github.com/lumilang/lumilang-engine">Engine</a> · <a href="https://github.com/lumilang/lumilang-tools">Tools</a> · <a href="https://github.com/lumilang/lumilang-interfaces">Interfaces</a> · <a href="https://github.com/lumilang/lumilang-firmware">Firmware</a> · <a href="https://github.com/lumilang/lumilang-homeassistant">Home Assistant</a></p>

<p align="center">
  <a href="https://lumilang.ai/gallery/#aquarium"><img src="https://raw.githubusercontent.com/lumilang/.github/main/profile/images/screens/aquarium.webp" width="49%" alt="An aquarium with five orange fish at 24.6 degrees, with oxygen and pH beside them"></a>
  <a href="https://lumilang.ai/gallery/#camper"><img src="https://raw.githubusercontent.com/lumilang/.github/main/profile/images/screens/camper.webp" width="49%" alt="A camper van cut open by a lake, with its battery, its water and its warmth"></a>
</p>

<p align="center"><sub>Real renders by the LumiLang engine. Tap one to try it in your browser.</sub></p>

## What it is

| In here | What it is |
|---|---|
| [`profile/`](profile/README.md) | The [organisation page](https://github.com/lumilang). |
| [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CLA.md`](CLA.md), [`SECURITY.md`](SECURITY.md) | The community files. |
| `actions/` | Shared actions. |
| `.github/workflows/` | Reusable workflows, among them the CLA, register and runner checks. |

A tag is never moved: a change is a new tag. A caller pins the tag's full commit and names the tag in a comment.

## Runner choice

A job runs on the project's own runners only when the code it runs is trusted, and on GitHub's otherwise; a fork's pull
request never reaches them and gets no secret. [docs/ci.md](docs/ci.md) holds the rule, the expression every job carries,
the check that enforces it and what a job may rely on.

## The LumiLang family

**A document** says what a screen shows. The **tools** check it, the **engine** draws it, the **firmware** puts it on a
board, and a server such as **Home Assistant** sends it there together with the values it shows.

| Repository | Its part |
|---|---|
| [lumilang-engine](https://github.com/lumilang/lumilang-engine) | The LumiLang language, and the engine that draws it. |
| [lumilang-tools](https://github.com/lumilang/lumilang-tools) | Checks and formats a document before a panel gets it. |
| [lumilang-firmware](https://github.com/lumilang/lumilang-firmware) | Turns an ESP32 board with a display into a panel. |
| [lumilang-homeassistant](https://github.com/lumilang/lumilang-homeassistant) | Puts your Home Assistant devices on panels. |
| [lumilang-interfaces](https://github.com/lumilang/lumilang-interfaces) | What the repositories agree on: requirements, ids, test vectors. |
| **.github** (you are here) | Shared workflows, the contributor agreement, the organisation page. |

## Contributing and licence

Pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Report a security problem as [SECURITY.md](SECURITY.md) says.

AGPL-3.0-only, see [LICENSE](LICENSE). The licence does not grant the LumiLang name or logo.
