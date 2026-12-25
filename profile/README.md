<p align="center">
  <a href="https://lumilang.ai">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
      <img src="images/logo-light.svg" width="420" alt="LumiLang">
    </picture>
  </a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/panel-on-board-dark.png">
    <img src="images/panel-on-board-light.png" width="600" alt="A wide LumiLang touch panel on a bare green circuit board with its ESP32-S3 module, display ribbon and USB-C socket. The panel shows a house with solar panels, its power to spare or from the grid, and the time.">
  </picture>
</p>

<p align="center"><strong><a href="https://lumilang.ai">lumilang.ai</a></strong>: touch live screens in your browser and describe one of your own.</p>

**One language for touch screens.** You write a screen as one small JSON file, and the LumiLang engine draws it: on a panel with an ESP32 chip, on Android and in your browser. A server sends the file and the values in it; a person or an AI writes it. Change the file and the screen changes, without new firmware or a new app.

<p align="center">
  <img src="images/house-day.gif" width="640" alt="A house drawn by LumiLang turns through one day: the sun moves, the solar panels fill, the lights come on at dusk and the power figure in the corner follows.">
</p>

## What it does

- **Draws rich, live screens on small boards.** Scenes, dials, charts and controls, laid out in millimetres, so one file fits a round, square or wide panel.
- **Answers a finger.** Taps, drags and turns change the screen at once and tell the server what happened.
- **Works with Home Assistant.** Add a panel, drag your devices onto it, and touch it: the light goes off. The integration is in a closed preview.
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

## Repositories

The code is licensed under AGPL-3.0.

Public now:

- **[lumilang-homeassistant](https://github.com/lumilang/lumilang-homeassistant)**: the Home Assistant integration that puts your entities on LumiLang screens.

Coming soon, being prepared for release:

- **lumilang-engine**: the LumiLang language and the engine that draws it.
- **lumilang-tools**: the document checker, formatter and editor support.
- **lumilang-firmware**: firmware that turns an ESP32 board with a display into a LumiLang panel.
- **lumilang-android**: LumiLang for Android: screens, live wallpaper and home-screen widgets.
- **lumilang-interfaces**: the requirements the repositories share.

Contributions are welcome: see [CONTRIBUTING.md](https://github.com/lumilang/.github/blob/main/CONTRIBUTING.md).
