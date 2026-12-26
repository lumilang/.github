<p align="center">
  <a href="https://lumilang.ai">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
      <img src="images/logo-light.svg" width="420" alt="LumiLang">
    </picture>
  </a>
</p>

<p align="center"><strong><a href="https://lumilang.ai">lumilang.ai</a></strong>: touch live screens in your browser and describe one of your own.</p>

**One language for touch screens.** You write a screen as one small JSON file, and the LumiLang engine draws it. The engine runs on microcontrollers like the ESP32, on Android and in your browser. A server sends the file and the values in it; a person or an AI writes it. Change the file and the screen changes, without new firmware or a new app.

<p align="center">
  <img src="images/house-day.gif" width="640" alt="A house drawn by LumiLang turns through one day: the sun moves, the solar panels fill, the lights come on at dusk and the power figure in the corner follows.">
</p>

## What it does

- **Draws rich, live screens on small boards.** Scenes, dials, charts and controls, laid out in millimetres, so one file fits a round, square or wide panel.
- **Answers a finger.** Taps, drags and turns change the screen at once and tell the server what happened.
- **Works with Home Assistant.** Add a panel, drag your devices onto it, and touch it: the light goes off. The integration is an early preview.
- **Follows light and dark.** The same file draws by day and by night, in colour or on a black-and-white e-paper.
- **Lets an AI write the screen.** Describe what you want to see, and the AI writes the file, checks it and looks at the drawn result.

<p align="center">
  <img src="images/living-room-day-night.png" width="800" alt="A living room's controls drawn twice, light by day and dark by night: a ceiling light at 72 %, a floor lamp, blinds open at 60 %, a fan, a television and two scenes.">
</p>

<p align="center">
  <img src="images/scenes.png" width="800" alt="Four scenes: an aquarium with water temperature and pH, a camper van with its battery and water, a kitchen garden with the weather and its beds, and a living room with a lamp at 70 %.">
</p>

<p align="center">
  <img src="images/home-assistant.png" width="560" alt="A panel made by the Home Assistant integration: the living room light at 60 %, the heating set to 21 degrees and a blind open at 70 %.">
</p>

<p align="center">
  <img src="images/devices.png" width="800" alt="Three device screens: a round thermostat at 19.0 and 22.5 degrees, an espresso machine at 93 degrees, and a washing machine in the dark theme, ready to start a cotton wash.">
</p>

<p align="center">
  <img src="images/charts-and-e-paper.png" width="800" alt="A chart of electricity prices that shows the cheapest hour, and a black-and-white e-paper screen for the front door with the week's weather.">
</p>

Every picture on this page is a real render of a LumiLang file by the engine, the same one that runs on the panels.

## Try it

- **[lumilang.ai](https://lumilang.ai)**: touch the screens in your browser, read their files, and describe a screen of your own in the [writer](https://lumilang.ai/#describe).
- **[Your own AI](https://lumilang.ai/#ai)**: add LumiLang as a connector (an MCP server) to your AI app, and it can write, check and draw screens too.
- **[Install on a panel](https://lumilang.ai/install/)**: flash an ESP32 display board from your browser over USB, in a few minutes.
- **[Draw a screen on your computer](https://github.com/lumilang/lumilang-engine#quick-start)**: build the engine on Linux and render an example to a picture.

## Repositories

LumiLang is an early preview: the language and the engine may still change. The code is licensed under AGPL-3.0.

| Repository | What it holds |
|---|---|
| [lumilang-engine](https://github.com/lumilang/lumilang-engine) | The LumiLang language and the engine that draws it. |
| [lumilang-tools](https://github.com/lumilang/lumilang-tools) | The document checker, the formatter and the editor support. |
| [lumilang-interfaces](https://github.com/lumilang/lumilang-interfaces) | The contracts the repositories share: requirements, ids and test vectors. |
| [lumilang-homeassistant](https://github.com/lumilang/lumilang-homeassistant) | LumiLang for Home Assistant: your devices on LumiLang screens. |
| Panel firmware | Turns an ESP32 board with a display into a LumiLang panel. Not public yet. |
| LumiLang for Android | Screens, live wallpaper and home-screen widgets on Android. Not public yet. |
| [.github](https://github.com/lumilang/.github) | Shared workflows, the contributor agreement and this profile. |

A document says what a screen shows. The tools check it, the engine draws it, and a server such as the Home Assistant
integration sends it to a panel together with the values it shows.

Contributions are welcome: see [CONTRIBUTING.md](https://github.com/lumilang/.github/blob/main/CONTRIBUTING.md).
