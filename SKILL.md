---
name: primer-workspace-player
description: Author and play JSON workspaces in PrimerTour Explore or package a scene as a standalone direct-launch APK from the saved Android project template.
---

# PrimerTour workspace player

Resolve script and asset paths from this skill directory.

## Compatibility boundary

On PICO Space Pro, download and install **Primer** from **Vibe Lab**. Direct-play launchers require workspace playback protocol 2. Use a compatible build from Vibe Lab when it is available.

Author for the PrimerTour app already installed by the user. Use the [version 1 format](references/workspace-format.md), the available Explore catalogue, and supported clips. Check the complete JSON against the documented fields and limits before launching or packaging it. Primer rejects unknown keys. Workspace v1 has no support for authored speech, audio, captions, or custom assets. For requests like a conversation, stage the beat with supported gestures and pauses, and tell the user which requested behavior the scene could not include.

Leave the main PrimerTour app source and installation alone during workspace work. If the installed app lacks the required playback support, explain the prerequisite and deliver the compatible JSON for a supported installation. A requested standalone launcher APK can carry the JSON and start an already compatible PrimerTour installation.

## Discover capabilities and plan placement

Start with the [saved capability profile](assets/workspace-capabilities.json). It contains the known PrimerTour build, workspace fields and actions, asset IDs, clip durations, fitted bounds, and contact shapes. Read the file directly or filter it locally with `--asset`:

```sh
python3 scripts/workspace_info.py --asset girl --asset bag
```

Reuse the saved data for subsequent scenes on the same verified build. For a new target, an app update, or an unknown build, run `workspace_info.py --device DEVICE_ID` once to compare the installed APK's SHA-256 with the saved profile. `verified` confirms the match. `unverified` reports the installed version and explains why it could not use the profile. An offline lookup reports `reference`. Character unlocks remain conditional on the target.

Use `fittedBoundsAtScale1` for layout and clip bounds for room around moving characters. The bounds are local to each fitted model at `scale: 1`. Scale, yaw, then translate them. For contact between parts, use `contactShapes` where available and check the corresponding pose or mesh at the intended clip time. The bag's outer box includes the stand, and the Punch clip's swept box includes every frame. Neither box on its own establishes fist-to-leather contact. Check the positions after Primer snaps waypoints and constrains models.

## Author and play

1. Read [the version 1 format](references/workspace-format.md). Start from [the sample](assets/wave-and-walk.json) and save a UTF-8 `.json` file. Use the current Explore asset and clip identifiers.
2. Select the intended PICO target explicitly. Launch on its existing compatible PrimerTour installation from the local file:

   ```sh
   python3 scripts/play_workspace.py /path/to/workspace.json --device DEVICE_ID
   ```

   Add `--read-only` to request the Replay and Quit panel on a build that supports playback modes. On the headset, a file manager that grants read access can open an `application/json` file with Primer. The app opens the Explore container, loads all objects, and enters **Try** automatically.
3. Check the device log for this launch and workspace name:

   ```sh
   pico-cli app logcat --device DEVICE_ID --package com.pico.spatial.primertour --tag PrimerWorkspace --lines 25
   ```

   `WORKSPACE_PLAYING` confirms the objects loaded and the workspace entered Try. `WORKSPACE_REJECTED` gives the import error. `WORKSPACE_LOAD_FAILED` means a model failed to load. When motion matters, verify its final pose or timeline state in Explore. An Android activity start alone confirms delivery of the request.

Use **Replay** to restart playback. In an editable session, **Back to Build** opens the current scene in the editor. The imported scene is an in-memory Explore session. Keep the JSON file as the reusable source. A new valid launch replaces the previous imported scene.

## Package a workspace APK

Build from the [standalone Android template](assets/workspace-launcher/README.md) using JDK 17 or newer and Android SDK Platform 35. Run from this skill directory:

```sh
python3 scripts/build_workspace_apk.py /path/to/workspace.json --output /path/to/Scene.apk
```

The builder stages a temporary copy of the template, packages the supplied JSON, and verifies the asset inside the output APK. Add `--editable` to enable **Back to Build**. The default opens in read-only playback with **Replay** and **Quit**. Use `--application-id` and `--app-name` when the user wants a separately installed launcher with its own label. If the machine builds through a Maven mirror, pass it with `--maven-mirror`. Use `--offline` when the required Gradle dependencies are cached.

For a requested device launch, install the generated APK alongside PrimerTour with playback protocol 2. Tapping the launcher icon sends the bundled document directly to Primer's Explore volume. Confirm `WORKSPACE_PLAYING` for that workspace name and check the `editable` field against the requested mode.

The launcher uses the explicit `com.pico.spatial.primertour.action.PLAY_WORKSPACE` intent to Primer's `.platform.LaunchActivity` with `workspace_json_base64` and the Boolean `workspace_editable`. The receiving activity advertises `com.pico.spatial.primertour.workspace_playback_protocol`.
