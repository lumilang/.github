<p align="center">
  <a href="https://lumilang.ai">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
      <img src="images/logo-light.svg" width="420" alt="LumiLang">
    </picture>
  </a>
</p>

<p align="center"><strong><a href="https://lumilang.ai">lumilang.ai</a></strong>: touch live screens in your browser and describe one of your own.</p>

<p align="center"><strong><a href="https://lumilang.ai/install/">Install LumiLang on an ESP32 display board</a></strong>: plug it into your computer by USB, and the site writes the firmware from the browser. Needs Chrome or Edge on a computer.</p>

**One language for touch screens.** You write a screen as one small JSON file, and the LumiLang engine draws it. The engine runs on microcontrollers like the ESP32, on Android and in your browser. A server sends the file and the values in it; a person or an AI writes it. Change the file and the screen changes, without new firmware or a new app.

<p align="center">
  <a href="https://lumilang.ai/gallery/#house">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="images/screens/house.webp">
      <img src="images/screens/house-day.webp" width="640" alt="A house drawn by LumiLang turns through one day: the sun moves, the solar panels fill, the lights come on at dusk and the power figure in the corner follows.">
    </picture>
  </a>
</p>

<p align="center"><strong>Tap a picture to try it:</strong> each one opens that screen live in your browser, ready to touch.</p>

## What it does

- **Draws rich, live screens on small boards.** Scenes, dials, charts and controls, laid out in millimetres, so one file fits a round, square or wide panel.
- **Answers a finger.** Taps, drags and turns change the screen at once and tell the server what happened.
- **Works with Home Assistant.** Add a panel, drag your devices onto it, and touch it: the light goes off. The integration is [ready to download](https://github.com/lumilang/lumilang-homeassistant#install).
- **Follows light and dark.** The same file draws by day and by night, in colour or on a black-and-white e-paper.
- **Lets an AI write the screen.** Describe what you want to see, and the AI writes the file, checks it and looks at the drawn result.

<p align="center">
  <a href="https://lumilang.ai/gallery/#controls"><img src="images/screens/controls-day.webp" width="40%" alt="A living room's controls by day: the ceiling light at 72 %, a floor lamp, blinds open at 60 %, a fan, a television and two scenes"></a>
  <a href="https://lumilang.ai/gallery/#controls"><img src="images/screens/controls-night.webp" width="40%" alt="The same living room controls by night, drawn dark from the same file"></a>
</p>

<p align="center">
  <a href="https://lumilang.ai/gallery/#aquarium"><img src="images/screens/aquarium.webp" width="49%" alt="An aquarium with five orange fish at 24.6 degrees, with oxygen and pH beside them"></a>
  <a href="https://lumilang.ai/gallery/#camper"><img src="images/screens/camper.webp" width="49%" alt="A camper van cut open by a lake, with its battery, its water and its warmth"></a>
  <a href="https://lumilang.ai/gallery/#garden"><img src="images/screens/garden.webp" width="49%" alt="A kitchen garden with four rows of vegetables; the tomatoes are dry at 24 %"></a>
  <a href="https://lumilang.ai/gallery/#stag"><img src="images/screens/stag.webp" width="49%" alt="A lamp at 70 % over a table; the shadow of a vase on the wall is a stag"></a>
</p>

<p align="center">
  <a href="https://lumilang.ai/home-assistant/"><img src="images/home-assistant.png" width="560" alt="A panel made by the Home Assistant integration: the living room light at 60 %, the heating set to 21 degrees and a blind open at 70 %."></a>
</p>

<p align="center">
  <a href="https://lumilang.ai/gallery/#thermostat"><img src="images/screens/thermostat.webp" width="32%" alt="A round thermostat: 19.0 degrees in the room, set to 22.5"></a>
  <a href="https://lumilang.ai/gallery/#espresso"><img src="images/screens/espresso.webp" width="32%" alt="An espresso machine cut open, its boiler at 93 degrees"></a>
  <a href="https://lumilang.ai/gallery/#washer"><img src="images/screens/washer.webp" width="32%" alt="A washing machine in the dark theme, ready to start a cotton wash"></a>
</p>

<p align="center">
  <a href="https://lumilang.ai/gallery/#chart-price"><img src="images/screens/chart-price.webp" width="49%" alt="A chart of electricity prices, the cheapest three hours from 02:00 in green"></a>
  <a href="https://lumilang.ai/gallery/#paper-door"><img src="images/screens/paper-door.webp" width="49%" alt="A black-and-white e-paper screen for the front door: 9 degrees, rain from 15:00, take the umbrella"></a>
</p>

Every picture on this page is a real render of a LumiLang file by the engine, the same one that runs on the panels.

## Try it

- **[lumilang.ai](https://lumilang.ai)**: touch the screens in your browser, read their files, and describe a screen of your own in the [writer](https://lumilang.ai/#describe).
- **[Your own AI](https://lumilang.ai/#ai)**: add LumiLang as a connector (an MCP server) to your AI app, and it can write, check and draw screens too.
- **[Draw a screen on your computer](https://github.com/lumilang/lumilang-engine#quick-start)**: build the engine on Linux and render an example to a picture.
- **[Run a panel on your computer](https://github.com/lumilang/lumilang-firmware#quick-start-no-board-needed)**: the panel's own code as a Linux program, no board needed.

## Repositories

A document says what a screen shows. The tools check it, the engine draws it, the firmware puts it on a board, and a
server such as Home Assistant sends it there together with the values it shows.

| Repository | Its part |
|---|---|
| [lumilang-engine](https://github.com/lumilang/lumilang-engine) | The LumiLang language, and the engine that draws it. |
| [lumilang-tools](https://github.com/lumilang/lumilang-tools) | Checks and formats a document before a panel gets it. |
| [lumilang-firmware](https://github.com/lumilang/lumilang-firmware) | Turns an ESP32 board with a display into a panel. |
| [lumilang-homeassistant](https://github.com/lumilang/lumilang-homeassistant) | Puts your Home Assistant devices on panels. |
| [lumilang-interfaces](https://github.com/lumilang/lumilang-interfaces) | What the repositories agree on: requirements, ids, test vectors. |
| [.github](https://github.com/lumilang/.github) | Shared workflows, the contributor agreement, the organisation page. |
| LumiLang for Android | Screens, live wallpaper and home-screen widgets on Android. Not public yet. |

LumiLang is growing fast, and your feedback shapes it: open an issue in any of these repositories. The language and the
engine may still change between versions. The code is licensed under AGPL-3.0.
Contributions are welcome: see [CONTRIBUTING.md](https://github.com/lumilang/.github/blob/main/CONTRIBUTING.md).
