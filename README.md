<p align="center"><a href="https://galasulin.github.io/smart-home-showcase/"><img src="docs/showcase/hero.png" alt="AI-first smart home on Home Assistant: Hebrew RTL dashboard, front-door vision AI and Home Front Command alert automation" width="100%"></a></p>

<div align="center">

# AI-First Smart Home

**A Home Assistant house I designed and built from scratch: vision AI at the front door, automated missile-alert response and a Telegram command center, native in Hebrew.**

🇬🇧 English · 🇮🇱 [עברית](README.he.md)

![Home Assistant](https://img.shields.io/badge/Home_Assistant-2026.12-18BCF2?style=for-the-badge&logo=homeassistant&logoColor=white)
![Gemini](https://img.shields.io/badge/Vision_AI-Google_Gemini-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![Zigbee](https://img.shields.io/badge/Zigbee2MQTT-local_mesh-FFC135?style=for-the-badge&logo=zigbee&logoColor=black)
![Telegram](https://img.shields.io/badge/Telegram-command_center-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)

![Frigate](https://img.shields.io/badge/Frigate-local_NVR-1f2937?style=flat-square)
![MQTT](https://img.shields.io/badge/MQTT-Mosquitto-660066?style=flat-square&logo=mqtt&logoColor=white)
![Jinja](https://img.shields.io/badge/Jinja2-templating-B41717?style=flat-square&logo=jinja&logoColor=white)
![Matter](https://img.shields.io/badge/Matter-ready-4a5568?style=flat-square)
![RTL](https://img.shields.io/badge/UI-Hebrew_RTL_native-2F8F5B?style=flat-square)
![Mobile](https://img.shields.io/badge/Dashboards-mobile--first-7c3aed?style=flat-square)
![Status](https://img.shields.io/badge/Status-running_24%2F7-success?style=flat-square)

[**Live demo**](https://galasulin.github.io/smart-home-showcase/) · [Screens](#screens) · [Architecture](#architecture) · [Tech](#technical-parameters)

</div>

> **Showcase repository.** It documents how the house works and why it was built that way. Nothing here connects to the real home. No camera frames, floor-plan file or dimensions, location, names, serials, account numbers or chat IDs are published. The live demo is a faithful recreation that runs on demo data: click the dashboard, fire a simulated missile alert, and run the door-camera AI on seven hallway scenarios.

## At a glance

| | |
|---|---|
| **Type** | Smart-home system (Home Assistant OS) + interactive showcase site |
| **Status** | Running 24/7 in a real apartment |
| **Stack** | Home Assistant 2026.12 · Zigbee2MQTT · Mosquitto · Frigate · go2rtc · LLM Vision + Gemini · Telegram |
| **My role** | Design, hardware, automations, dashboards, AI prompts, this showcase |
| **Live demo** | [galasulin.github.io/smart-home-showcase](https://galasulin.github.io/smart-home-showcase/) |
| **Languages** | Hebrew (UI, voice, notifications) · English (docs, examples) |

| 770 | 93 | 60 | 23 | 11 | 12 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **entities** | **automations** | **integrations** | **HACS components** | **add-ons** | **dashboard views** |

## Screens

<table>
<tr>
<td width="33%"><a href="assets/dashboard-desktop.jpg"><img src="assets/dashboard-desktop.jpg" width="100%" alt="Home view, glass cards, RTL, live state"></a><br><sub><b>Home view</b> · glass cards, RTL, live state</sub></td>
<td width="33%"><a href="assets/dashboard-electricity.png"><img src="assets/dashboard-electricity.png" width="100%" alt="Electricity, smart meter, bill forecast, tariff"></a><br><sub><b>Electricity</b> · smart meter, bill forecast, tariff</sub></td>
<td width="33%"><a href="assets/dashboard-alert.png"><img src="assets/dashboard-alert.png" width="100%" alt="Alert mode, countdown and actions taken (recreation)"></a><br><sub><b>Alert mode</b> · countdown and actions taken (recreation)</sub></td>
</tr>
<tr>
<td><a href="assets/mobile.png"><img src="assets/mobile.png" width="100%" alt="Mobile, home, rooms, electricity"></a><br><sub><b>Mobile</b> · home, rooms, electricity</sub></td>
<td><a href="assets/door-ai-arriving.png"><img src="assets/door-ai-arriving.png" width="100%" alt="Door AI, resident arriving, no alert"></a><br><sub><b>Door AI</b> · resident arriving, no alert</sub></td>
<td><a href="assets/door-ai-courier.png"><img src="assets/door-ai-courier.png" width="100%" alt="Door AI, courier at the door, urgent route"></a><br><sub><b>Door AI</b> · courier at the door, urgent route</sub></td>
</tr>
<tr>
<td><a href="assets/telegram.png"><img src="assets/telegram.png" width="100%" alt="Telegram bot, AI looks and one-tap fixes (demo)"></a><br><sub><b>Telegram bot</b> · AI looks and one-tap fixes (demo)</sub></td>
<td><a href="assets/home-front-alert.png"><img src="assets/home-front-alert.png" width="100%" alt="Alert timeline, the first 90 seconds"></a><br><sub><b>Alert timeline</b> · the first 90 seconds</sub></td>
<td></td>
</tr>
</table>

<sub>Real screenshots of the running system, captured card by card. Before capture, people's names, IP addresses and bill amounts were replaced in the page, the real floor plan was swapped for an illustration, presence and lock state were hidden, and shutters are shown closed. The alert dashboard is a recreation, since a real alert can't be staged on demand. Backgrounds: the <a href="https://github.com/willsanderson/Hemma">Hemma</a> demo image (MIT) and an original illustration.</sub>

### Dashboard V4 (December 2026)

<table>
<tr>
<td width="20%" valign="top"><a href="assets/v4/v4-01-home.webp"><img src="assets/v4/v4-01-home.webp" width="100%" alt="Home"></a><br><sub><b>Home</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-02-home-plan.webp"><img src="assets/v4/v4-02-home-plan.webp" width="100%" alt="Rooms at a glance"></a><br><sub><b>Rooms at a glance</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-03-climate.webp"><img src="assets/v4/v4-03-climate.webp" width="100%" alt="Climate"></a><br><sub><b>Climate</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-04-shutters.webp"><img src="assets/v4/v4-04-shutters.webp" width="100%" alt="Shutters"></a><br><sub><b>Shutters</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-05-room-parents.webp"><img src="assets/v4/v4-05-room-parents.webp" width="100%" alt="Parents&#x27; room"></a><br><sub><b>Parents' room</b></sub></td>
</tr>
<tr>
<td width="20%" valign="top"><a href="assets/v4/v4-06-room-kids.webp"><img src="assets/v4/v4-06-room-kids.webp" width="100%" alt="Kids&#x27; room"></a><br><sub><b>Kids' room</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-07-room-salon.webp"><img src="assets/v4/v4-07-room-salon.webp" width="100%" alt="Living room"></a><br><sub><b>Living room</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-08-electricity.webp"><img src="assets/v4/v4-08-electricity.webp" width="100%" alt="Electricity"></a><br><sub><b>Electricity</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-09-power-by-device.webp"><img src="assets/v4/v4-09-power-by-device.webp" width="100%" alt="Cost by device"></a><br><sub><b>Cost by device</b></sub></td>
<td width="20%" valign="top"><a href="assets/v4/v4-10-floorplan.webp"><img src="assets/v4/v4-10-floorplan.webp" width="100%" alt="Floor plan overlay"></a><br><sub><b>Floor plan overlay</b></sub></td>
</tr>
</table>

<p align="center"><img src="assets/v4/model-3d.gif" alt="Live 3D model of the apartment" width="560"></p>

<sub>Phone-size screenshots of the running dashboard. Before capture, children's names became "Kids' room", the IP address and site names were replaced, camera, presence and lock cards were hidden, shutters are shown closed, and every number on the electricity screens was replaced with a demo value. The 3D model is a render of the custom card with demo states; the plan file, the PDF and the dimensions are not published.</sub>

## What it is

Most smart homes stop at "turn the light on from your phone". This house **understands what is happening** and says so in plain Hebrew. The front-door camera works out whether a person is coming home, leaving, a neighbour walking to the elevators, or a courier at our door. When a **Home Front Command** alert hits the area, the house handles the first 90 seconds by itself. Both phones can ask *"מה קורה בסלון?"* ("what's going on in the living room?") in Telegram and get a one-line answer written by a vision model.

The rule is **local where it matters**: Zigbee never touches a vendor cloud, and video is decoded and analysed on the LAN by Frigate. Cloud is used deliberately: a few frames go to Gemini, notifications go out through Telegram and mobile push, speech uses cloud TTS, and a few appliances (vacuums, AC, TVs) are cloud integrations.

> **Design philosophy:** automations should *help* the people living in the house, never fight them. The house acts on its own only in emergencies. For comfort it asks first and waits for a tap.

## Key capabilities

| Capability | How it works |
|---|---|
| **Front-door vision AI** | **3 snapshots, about a second apart,** go to Gemini in order, with a written hallway map and an enum-constrained JSON schema. Direction comes from **which way the person faces and how their size changes across the frames**, with a hint from the smart lock. A second provider steps in when the first one fails. A four-way router decides who gets what. |
| **Missile-alert choreography** | Lights the shelter path, closes all six shutters, turns the AC off, sends **critical pushes that bypass silent mode** and runs a **spoken Hebrew countdown**. `mode: restart`, so a second alert restarts the routine cleanly. |
| **Telegram command center** | `/salon`, `/entrance` or free text grabs a live frame and returns a one-line AI answer. Inline buttons turn off lights, close shutters or stop the AC. Locked to a **two-user allow-list**. |
| **Leaving-home summary** | Three minutes after a phone leaves the zone, one message lists every light still on, every open shutter with its %, and the AC, lock and water heater, each with **a one-tap fix button**. |
| **mmWave presence fan** | PIR + mmWave radar. Starts only after **a full minute of radar-confirmed presence** and has **three independent off-paths**, so a stuck sensor can't leave it running. |
| **Self-healing and forecasting** | Zigbee restarts itself and escalates. **Battery death is predicted** from a 30-day drain trend, 45 days ahead. Backups are audited, websites are probed for uptime, an energy watchdog flags a +40% day. |
| **Known-exit suppression** | If the smart lock was **just used**, a person at the door is one of us leaving, so the alert is suppressed. |
| **Quiet hours** | No spoken announcements **23:00–08:00**. Telegram and mobile push always go out. |
| **Hand-built dashboards** | 12 views with mushroom, card-mod and layout-card, glass surfaces, a coloured 3 px top rail per domain, Jinja-driven state, native right-to-left. |

## Architecture

![Architecture](docs/showcase/architecture.png)

Devices sit at the bottom: a local Zigbee mesh, cameras, and a handful of Wi-Fi and cloud appliances, plus live feeds such as Home Front Command alerts and the national utility's smart meter. Zigbee traffic flows through Zigbee2MQTT into Mosquitto, and video flows through go2rtc and Frigate, so both stay on the LAN. The Home Assistant core runs 93 automations, 11 scripts and the state helpers (counters, timers, 30-day `statistics` sensors). Only the camera vision calls leave the house: LLM Vision sends a few still frames to Gemini, or to a backup provider when Gemini fails, and gets back a JSON object. Every alert goes out through one notification script to Telegram, mobile push, Hebrew TTS and the dashboards.

| Layer | What runs there |
|---|---|
| **Devices** | Zigbee mesh (mmWave + PIR radars, temperature/humidity, 6 shutter motors, wall switches), doorbell + indoor cameras, smart lock, AC, 2 robot vacuums, TVs, IR/RF hub, intercom, Matter |
| **Local transport** | Zigbee2MQTT → Mosquitto MQTT · go2rtc / WebRTC for low-latency video · **Frigate NVR** for on-LAN object detection |
| **Core** | 93 automations (`mode` / `max_exceeded` chosen per job) · 11 scripts · counters, timers, 30-day `statistics` sensors, groups · automatic backups |
| **AI** | LLM Vision → Google Gemini, with a second provider as backup: `image_analyzer` for the door (3 ordered snapshots), the indoor alert, the nursery night check and the Telegram looks · timeline + digests |
| **Outputs** | Telegram bot · mobile push (critical channel) · Hebrew TTS with quiet hours · 12 dashboard views · actuators |
| **Operations** | Studio Code Server · Samba · HACS (23 components) · an MCP server for AI-assisted maintenance |

### Flow

```mermaid
flowchart LR
    A[Doorbell person sensor ≥ 1 s<br/>or bell press] --> B[3 snapshots, ~1 s apart<br/>llmvision.image_analyzer · Gemini]
    B -->|JSON: facing · size · location · alert| H[Direction check<br/>+ Hebrew check]
    B -.->|error / quota| G[Backup provider]
    G --> H
    G -.->|also failed| F[Fallback:<br/>photo + 'take a look']
    H --> C{Lock<br/>just used?}
    C -->|yes| N[Normal note]
    C -->|no| R{4-way router}
    R --> U[Urgent: high-priority push<br/>+ photo + Telegram]
    R --> S[Short: quiet push]
    R --> N
    U --> V[Hebrew TTS<br/>08:00–23:00 only]
```

## Technical parameters

| Parameter | Value |
|---|---|
| Platform | Home Assistant 2026.12 on Home Assistant OS |
| Scale | 770 entities · 93 automations · 11 scripts · 60 integrations · 23 HACS components · 11 add-ons · 12 dashboard views |
| Add-ons (named) | Zigbee2MQTT, Mosquitto, Frigate, go2rtc, Matter Server, Studio Code Server, Samba, MCP server |
| Device transport | Zigbee → Zigbee2MQTT → MQTT (Mosquitto); video via go2rtc / WebRTC; Matter |
| Door AI trigger | Person sensor on ≥ 1 s, max one run per 2 min, or bell press |
| Door AI request | `llmvision.image_analyzer`, 3 ordered snapshots about 1 s apart, `temperature 0.1`, `continue_on_error` · backup provider, then one more try with the primary model |
| Door AI output schema | `facing` (4 enum values) · `size_trend` (4) · `location` (9) · `subject` (8) · `alert` (3: `high` / `normal` / `ignore`) + Hebrew `title` / `description` |
| False-alarm veto window | Recent smart-lock activity |
| Alert response | Critical push · shutter group to 0 % · AC off · spoken countdown 30 → 5 s · `mode: restart` |
| Presence fan | 60 s continuous mmWave presence to start · 3 independent off-paths |
| Battery forecast | `statistics` sensor (`change`, `max_age` 30 days) per battery · warns at ≤ 45 days left |
| Energy anomaly | Daily alert on a +40 % consumption day |
| Quiet hours (voice) | 23:00–08:00 |
| Telegram access | Allow-list of 2 user IDs, checked by every command automation |
| Digests | AI daily 20:00 · weekly Friday · stats report Sunday |
| Sanitised examples | 9 YAML files, 553 lines, `triggers:` / `actions:` syntax (HA 2024.10+), placeholders + `!secret` |
| Live showcase | Single `index.html` (~105 KB), inline JS/CSS, self-hosted Heebo + JetBrains Mono (OFL), no CDN, GitHub Pages |

## Engineering decisions

| # | Decision | Why | Trade-off |
|:-:|---|---|---|
| 01 | **Direction from change over time, not from one frame** | A single snapshot can't tell arriving from leaving. Three ordered frames, the way the person faces and explicit size-change rules can. | More tokens and about 2 s of latency per event. |
| 02 | **The model returns a schema, not prose** | Closed enums + low temperature make routing deterministic. The Hebrew free text is for humans only. | Anything outside the enums becomes `unknown`. |
| 03 | **Let other sensors veto a false alarm** | "The lock was just used" turned a nightly false "stranger at the door" into a normal note. | It only works if the lock reports its state reliably. |
| 04 | **Every AI path has a dumb fallback** | `continue_on_error` + a photo-only branch: if the cloud is down you still get the picture. | Extra branches to maintain and test. |
| 05 | **Ask, don't act, when you might be wrong** | Shutters close automatically only in emergencies. Sun, heat and rain produce a question and a button. | Comfort actions need a tap. |
| 06 | **One notification script, one change point** | `audience` / `critical` / `keyboard` / `channels` fields. Swapping a phone means editing one file, not 60 automations. | Every automation depends on one script. |
| 07 | **Assume sensors get stuck and radios drop** | Three independent off-paths for the fan; Zigbee restart → verify → escalate; backups audited by a separate automation. | More automations per feature. |

## What's new · 12.2026

- **Dashboard "Option 1 V4".** Twelve phone-first views: home, a view per room, systems, a floor plan with live state, electricity and cost per device. Glass cards over room backgrounds, with live 3D-style icons that follow each device's state.
- **A live 3D model of the apartment.** A custom card built on three.js: lights glow where they are on, shutters show their position, the door shows locked or open. Drag to rotate, zoom to a point, tap a room to focus on it.
- **Shutters in one panel.** Position, open, stop and close for every shutter, plus the groups "close all" and "open all".
- **The electricity tab.** Smart-meter consumption, a forecast for the next bill, the current tariff, and an estimated cost for each device by its run time.
- **Arriving or leaving, from three frames.** The door camera takes three snapshots in order, about a second apart, at the moment of detection. The model first fills in which way the person faces and whether they grow or shrink, and only then the location. The automation then checks that the two agree: someone facing the camera can't be "leaving". If the smart lock opened seconds before, that goes into the prompt as a hint.
- **A backup model for every camera description.** When the primary model fails or runs out of quota, a second provider gets the image. A description that did not come back in Hebrew is not sent: the door camera builds a Hebrew sentence from the structured fields, and the other cameras ask the backup model.
- **Nursery night check, exceptions only.** Every 15 minutes at night the working nursery cameras are checked, and a Telegram message goes out only when something needs attention. A quiet night sends nothing.
- **A TV remote on the dashboard.** Arrows, OK, back and the other remote keys for the living-room TV, inside the room view.
- **Four one-tap scenes.** Good night, leaving home, movie night and morning, as buttons on the home view. Each one sets lights and shutters together. Leaving home closes every shutter except the balcony one: if that is open, both phones get a question with "yes, close" and "no, leave it". It closes only on a yes, and with no answer within a minute it stays as it is.
- **A memory leak, found on a graph.** After every restart the machine's memory climbed about 30 MiB an hour until the LLM Vision integration was reloaded. The first fix, an automation that reloads it five minutes after start-up, looked done. On the next restart it failed quietly, because the reload action takes one entry ID and it was given a list, and memory went from 3.2 GB to 4.5 GB in under two days. It now reloads the entries one at a time. In the first hour measured after that, memory stayed level. This works around the leak; it does not fix the integration itself.
- **The building intercom camera on the dashboard, through go2rtc.** Its stream arrives over UDP, which Home Assistant's own stream worker could not receive here. go2rtc takes it in and hands Home Assistant a local TCP stream and a still image.
- **One entrance panel.** The door camera and the building entrance side by side, with the lock's last activity, door openings this week, a quick reply through the doorbell, and the siren behind a confirmation.
- **A timeline of camera events.** The latest events with a picture, a short AI description and the time, right on the home view.
- **Furniture in the 3D model.** The live model now has the sofa, beds, dining table, wardrobes and kitchen in place, so rooms are easy to tell apart.
- **All dashboards moved from YAML to storage mode.** The older dashboards were YAML files. All seven are now stored by Home Assistant and can be edited in its UI.
- **The numbers today (recounted 29.12):** 770 entities · 93 automations · 11 scripts · 60 integrations · 23 HACS components · 11 add-ons, on Home Assistant 2026.12.

## What's new (Oct 2026)

- **Door video analysis with `stream_analyzer`.** The front-door camera now sends **4 frames over 4 seconds** to the vision model, and the prompt carries a written map of the hallway's geography. That is what lets it tell **a neighbour walking past while someone stands at our door** apart from a visitor for us.
- **No false alarm on a known exit.** If the smart lock was **just used**, a person at the door is one of us leaving, so the alert is suppressed.
- **Guest-toilet fan on mmWave presence.** It starts only after **a full minute of continuous presence**, and it has **three independent ways to turn off**.
- **TS130F shutters keep their calibration.** These shutter modules were losing their end-stop calibration. The fix is in the **device settings over MQTT**, not in a workaround automation.
- **Quiet hours.** No spoken announcements **23:00–08:00**; Telegram and mobile push always go out.
- **80+ automations** in total.

Sanitised YAML for the quiet hours and the known-exit check: [`examples/quiet-hours-and-exit-suppression.yaml`](examples/quiet-hours-and-exit-suppression.yaml) (placeholder entity IDs and `!secret` only).

## Deep dive: a doorbell camera that knows which way you're walking

**The problem.** From a single snapshot, "someone is walking toward the door" and "someone is walking away" look almost the same. The first version of this automation described one frame and got it wrong often enough to be useless. The second sent a four-second clip. The current one sends three ordered snapshots and checks the model's answer against itself.

**The fix: judge motion, not a picture.**

1. **Trigger:** the doorbell's *person* sensor stays on for ≥ 1 s (rate-limited to one run per 2 min), or the doorbell is pressed.
2. The automation saves **3 snapshots, about a second apart**, and **`llmvision.image_analyzer`** sends them to Gemini in order, at `temperature 0.1`. The first one is also the photo that goes into the alert.
3. The prompt contains a **written map of the hallway**: which side is the stairwell, the elevators, the neighbours' doors, our doormat. It also has explicit rules. Facing the camera or growing across frames → arriving; back to the camera or shrinking → leaving; small and distant, crossing the hallway → passing by. A pet or shopping bags suggest a resident but **don't** decide direction. If it's unclear, the answer is `unknown`, never a guess. Permanent objects in the hallway are not events.
4. The model must answer in a **JSON schema with closed enums**, and fills in `facing` and `size_trend` before `location`. Routing reads fields, never free text. If the fields contradict each other, the automation corrects the direction.
5. **Context veto:** if the smart lock was just used, whoever is at the door is almost certainly a resident, so it's not urgent.
6. **Four-way router:** *fallback* (AI failed → still send the photo), *urgent* (bell, or a stranger at the door → high-priority push + photo + Telegram to both phones), *short* (passed too fast → quiet push, no photo), *normal*.
7. **Voice** only when it matters (at the door / arriving / bell / AI down), and only between 08:00 and 23:00.

<img src="assets/door-ai-arriving.png" alt="Door AI simulator: resident arriving with shopping" width="100%">

```jsonc
// What the model returns for the scenario above (description is Hebrew in production)
{
  "title": "Resident coming home",
  "description": "A person with shopping bags comes from the elevators toward our doormat; the figure grows across the sequence and faces the camera — entering the home.",
  "facing": "toward_camera",     // toward_camera | away_from_camera | sideways | not_visible
  "size_trend": "growing",        // growing | shrinking | same | single_frame
  "location": "arriving_home",   // at_door | arriving_home | leaving_home | hallway_passing | stairwell | garbage | elevators | unknown | empty
  "subject": "resident",         // delivery | neighbor | stranger | resident | child | pet | object | none
  "alert": "ignore"              // high | normal | ignore
}
```

<details>
<summary><b>Courier at the door → urgent route</b> (click)</summary>
<br/>
<img src="assets/door-ai-courier.png" alt="Door AI simulator: courier at the door, urgent" width="100%">
</details>

**Every AI step has a dumb fallback.** The vision call runs with `continue_on_error`. If Gemini fails, a second provider gets the photo, and then Gemini is tried once more. If all of them fail, the automation still delivers the photo with *"couldn't analyse, take a look"*, and still speaks. A cloud hiccup never swallows an alert.

Sanitised source: [`examples/door-camera-ai.yaml`](examples/door-camera-ai.yaml)

## Home Front Command: the first 90 seconds, automated

<img src="assets/home-front-alert.png" alt="Alert timeline" width="100%">

The trigger is the official alert sensor for the selected area. Then, in one run: it stamps the start time and increments the weekly counter, lights the path to the protected room, closes the shutter group, turns the AC off, sends a **critical push** (bypasses Do Not Disturb), and posts the alerted area names to Telegram. Next comes a Hebrew announcement on the living-room speaker, then a spoken **30 → 5 second countdown**. A separate automation announces when the alert is over.

During an alert the dashboard's status strip turns red and pulses, the countdown runs, and the cards show what the house already did (lights on, shutters at 0 %, AC off).

Source: [`examples/home-front-alert.yaml`](examples/home-front-alert.yaml)

## Telegram: talk to the house

<img src="assets/telegram.png" alt="Telegram bot conversation (demo)" width="100%">

- **On-demand looks:** `/salon`, `/entrance`, or plain Hebrew text. The bot takes a live frame, runs `llmvision.image_analyzer`, and answers in one line.
- **Actionable messages:** inline keyboards map to small command automations (`/close_lights`, `/close_shutters`, `/close_ac`, `/lock_door`, `/close_all`).
- **Security:** every command automation checks the sender against an **allow-list of two user IDs** before doing anything.
- **Digests:** every vision event is written to a timeline calendar. It's summarised daily at 20:00 and weekly on Friday. A Sunday report covers temperature records, door openings, alert count, network speed and the last backup.

## The dashboard

Twelve views, built by hand with **mushroom cards, card-mod and layout-card**. They have glass surfaces and a **coloured 3 px top rail per domain**, and every Jinja-driven card reacts to state. The whole UI is **native right-to-left**. **The electricity view** reads the national utility's smart meter directly: daily and monthly consumption, a forecast for the next bill, the last bill's details and the current tariff. See the [Screens](#screens) gallery.

## Everything else the house does

<details>
<summary><b>Full module list</b> (click)</summary>

| Area | Highlights |
|---|---|
| **Security** | Night door-open alert · door-left-open alerts at 5 and 15 min · auto-lock on departure · night lock reminder · Frigate person-in-living-room when nobody's home (optional) |
| **Safety** | Home Front Command alert + "alert over" · rain-coming-with-shutters-open warning (names each open shutter) · water-heater reminder after an hour · AC-on-with-nobody-home |
| **Comfort** | Personal welcome-home greetings · west-sun & heat shutter suggestion · midnight lights-off with a 23:55 warning and a Telegram *cancel* button · AC scripts for fan-speed cycling, swing and **Shabbat mode** · quiet hours for voice (23:00–08:00) |
| **Presence** | Phone-based person tracking · leaving-home summaries · mmWave bathroom presence · iBeacon tracking |
| **Energy** | Direct smart-meter integration · daily +40% anomaly alert · per-device electricity cost view |
| **Reliability** | Backup success / failure / cloud-upload / 3-day-gap alerts · Zigbee disconnect / reconnect / auto-restart + monthly report · website uptime probes |
| **Batteries** | Daily check · 30-day death forecast · shopping reminder when 3+ are low · lock-battery vacation mode · monthly report |
| **Reports** | AI daily (20:00) & weekly (Friday) digests · Sunday stats report · morning temperature report |

</details>

## Tech and engineering

- **Platform:** Home Assistant 2026.12 on Home Assistant OS, with 11 add-ons (Zigbee2MQTT, Mosquitto, Frigate, go2rtc, Matter Server, Studio Code Server, Samba, MCP server…).
- **Automation style:** modern `triggers:` / `actions:` syntax, trigger IDs + `choose` routers, `variables` blocks to keep templates readable, `namespace()` loops for inventories, and an explicit `mode` / `max_exceeded` per automation.
- **AI:** LLM Vision (HACS) with Google Gemini, using structured JSON output with enum constraints, multi-frame and single-image analysis, a second provider as backup, and a timeline calendar.
- **UI:** mushroom, card-mod (with a `style: >` fold scalar so Jinja is evaluated), layout-card grid, vertical-stack-in-card, apexcharts, mini-graph, navbar-card for a one-thumb bottom nav, and picture-elements floorplan.
- **Integrations of note:** Home Front Command alerts, the national utility's smart meter, Reolink, Dreame and Roborock, LG ThinQ / webOS, Broadlink, UptimeRobot, Waze travel time, PirateWeather.

## Repository layout

```
.
├── README.md / README.he.md      # this showcase (EN / HE)
├── index.html                    # the live interactive showcase (GitHub Pages)
├── .nojekyll
├── assets/                       # real screenshots (redacted), diagrams, self-hosted fonts
│   └── fonts/                    # Heebo + JetBrains Mono woff2 (OFL)
└── examples/                     # sanitised YAML: placeholders + !secret only
    ├── README.md
    ├── door-camera-ai.yaml
    ├── quiet-hours-and-exit-suppression.yaml
    ├── notify-household-script.yaml
    ├── home-front-alert.yaml
    ├── presence-fan.yaml
    ├── battery-forecast.yaml
    ├── leaving-home-summary.yaml
    ├── zigbee-self-heal.yaml
    └── sun-shutter-advisor.yaml
```

## Privacy & scope

| Published | Not published |
|---|---|
| Architecture, automation logic, prompt design, dashboard style, sanitised YAML with placeholder entity IDs and `!secret` references | Real camera frames, the floor-plan file and its dimensions (only a render of the 3D model is shown), address or location, names of the people living here, device serials, account / meter numbers, network addresses, chat IDs, tokens |

The examples are reference material, not a drop-in package. Prompts are translated from the Hebrew originals; spoken (TTS) strings stay in Hebrew because that is what the house actually says.

---

<div align="center"><b>Built by <a href="https://github.com/galasulin">Gal Asulin</a>, IT Manager</b></div>

<div align="center"><sub>Other showcases: <a href="https://github.com/galasulin/clinic-crm">clinic-crm</a> · <a href="https://github.com/galasulin/apostherapy-case-study">apostherapy-case-study</a> · <a href="https://github.com/galasulin/super-asulin-showcase">super-asulin-showcase</a> · <a href="https://github.com/galasulin/supermarket-barcode-scanner">supermarket-barcode-scanner</a></sub></div>
