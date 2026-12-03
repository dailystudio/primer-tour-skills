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

The icon pairs Primer's warm ivory background with a matte coral play cube. PICO OS uses the two artwork layers and their signed distance fields through the `icon.3d.list` and `icon.sdf.list` manifest entries. Android surfaces can use the flattened `ic_spatial_launcher` icon.

The cube was generated with ImageGen as a centered, transparent foreground. The prompt called for a softly beveled coral cube (`#E66F61`), an inset ivory play triangle (`#FCF7EE`), matte clay surfaces, and a near-front orthographic view. PICO CLI generated the final layer arrays, SDFs, and flattened launcher image.

<details>
<summary>ImageGen prompt</summary>

> Create the FOREGROUND LAYER ONLY for a small spatial launcher icon for Primer, a warm and friendly 3D learning workshop. A single unmistakable softly bevelled cube in Primer coral red (#E66F61), with a shallow inset warm ivory (#FCF7EE) right-pointing PLAY triangle on its front face, like a beautifully made matte clay toy. Soft peach-coral highlight on the top, slightly darker baked coral on the right side, restrained ambient occlusion and no outline. The dominant front face must be basically square and almost front-on, with the upper and right faces barely visible in a gentle, orthographic three-quarter view. The chunky ivory play triangle is centered on the front face and is easily legible at small app icon sizes. The cube is centered in a square image and occupies about the central 62% of width and height, with ample clear margins. Crisp independently usable true transparent cutout, no background, no disc or base plate, no floor shadow, no drop shadow beyond the object's silhouette, no words, no letters, no scene, no frame, no extra shapes. Quiet tactile Primer visual identity, simple strong logo execution, pastel coral rather than saturated red, polished soft-edged edges.

</details>
