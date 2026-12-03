# Primer Tour Skills

<img src="assets/workspace-launcher/src/main/res/mipmap-xxxhdpi/ic_spatial_launcher.png" width="112" alt="Primer workspace launcher icon">

Author JSON scenes for Primer's Explore workshop, play them on a PICO device or emulator, and package them as launchers with their own icons.

## Install Primer on PICO Space Pro

1. On your **PICO Space Pro**, open **Vibe Lab**, search for **Primer**, and install it.
2. Use a Primer build that supports **workspace playback protocol 2**. Look for V1.0.4 or a later compatible release when it is available in Vibe Lab.
3. Keep Primer installed alongside any scene launchers. Each launcher carries one workspace JSON file and opens the scene in Primer. Girl and Original Girl require their normal Explore unlocks.

[PICO's Vibe Lab overview](https://developer.picoxr.com/blog/vibelab-ai-workflow/)

## Use the skill

Clone this repository and start with [SKILL.md](SKILL.md). To install the skill in an agent, copy the full checkout into its skills directory under the name `primer-workspace-player`. The [workspace reference](references/workspace-format.md) documents the supported JSON fields, and the [saved capability profile](assets/workspace-capabilities.json) supplies catalogue IDs, clips, and model bounds for offline authoring.

From the repository root, use Python 3 to inspect the bundled reference data:

```sh
python3 scripts/workspace_info.py --asset mentor
```

Use `--device DEVICE_ID` to compare an installed build with the saved profile. The result is labeled `unverified` when the APK does not match the reference build.

## Play a scene

With PICO CLI installed on your computer, use `pico-cli device list` to find the exact device or emulator ID, then run:

```sh
python3 scripts/play_workspace.py assets/wave-and-walk.json --device DEVICE_ID
```

## Build a scene launcher APK

Set `JAVA_HOME` to JDK 17 or later and install Android SDK Platform 35. The build uses the [bundled Android template](assets/workspace-launcher/README.md), including the Primer-style PICO icon layers.

```sh
python3 scripts/build_workspace_apk.py assets/wave-and-walk.json \
  --output build/Wave-and-Walk.apk \
  --application-id com.example.primer.wavewalk \
  --app-name "Wave and Walk"
pico-cli app install build/Wave-and-Walk.apk --device DEVICE_ID
```

Open **Wave and Walk** from the device launcher. Primer loads the scene and offers **Replay** and **Quit**. Use `--editable` at build time to add **Back to Build**.
