# Primer Workspace Launcher template

This standalone Android project packages one Primer workspace JSON. On PICO Space Pro, install **Primer** from **Vibe Lab** before using the launcher. The installed Primer build must support workspace playback protocol 2.

## Build an APK

Use JDK 17 or newer and Android SDK Platform 35. Set `JAVA_HOME` and `ANDROID_HOME` for your machine. Run this from the template directory:

```sh
./gradlew assembleDebug -PprimerWorkspaceJson=/absolute/path/to/scene.json
```

On Windows, use `gradlew.bat`. The APK is in `build/outputs/apk/debug/workspace-launcher-debug.apk`. A build without the JSON property embeds the sample `workspace.json`.

| Gradle property | Effect |
| --- | --- |
| `primerWorkspaceEditable=true` | Enables **Back to Build**. The default is read-only with **Replay** and **Quit**. |
| `primerWorkspaceApplicationId=com.example.scene` | Allows this launcher to coexist with launchers for other scenes. |
| `primerWorkspaceName=My Scene` | Sets the installed launcher label. Quote the argument if it contains spaces. |
| `primerGradleMirror=https://example.com/maven` | Uses an optional Maven mirror for the standalone build. |

## Launcher icon

A flat coral play button sits on Primer's warm ivory background. PICO OS uses the two artwork layers and their signed distance fields through the `icon.3d.list` and `icon.sdf.list` manifest entries. Android surfaces can use the flattened `ic_spatial_launcher` icon.

ImageGen edited the transparent foreground. PICO CLI generated the foreground layer, SDF, and flattened launcher image.

<details>
<summary>ImageGen prompt</summary>

> Flatten this Primer launcher foreground into a clean, front-facing 2D play badge on true transparency. Keep the coral and warm ivory brand colors, the centered play motif, and generous empty margins. Render exactly one flat, evenly filled coral (#E66F61) rounded square, aligned to the canvas with all sides parallel, occupying roughly 59–62% of the square canvas. Give it a single warm ivory (#FCF7EE), right-pointing play triangle centered optically, with very slightly rounded corners. Use two solid colors with crisp antialiased edges, like a simple 2D vector app icon. Remove every cue of a cube: no visible top or side face, thickness, perspective, bevel, extrusion, highlights, gradients, texture, shadows, outlines, background tile, or text. Outside the coral rounded square must be fully transparent. Keep the play symbol cleanly legible at small launcher sizes.

</details>
