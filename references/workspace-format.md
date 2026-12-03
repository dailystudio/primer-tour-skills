# Primer workspace JSON v1

Save a UTF-8 file up to 48 KiB. Field names and enum values are case-sensitive. Omit optional fields to use their defaults.

Use only the fields listed below. The installed importer rejects unknown keys. Version 1 has no fields for dialogue, audio, or captions. The catalogue supplies all assets and clips.

| Scope | Fields |
| --- | --- |
| Workspace | `version` is `1`. `name` is optional. `objects` contains 1–24 entries in placement order. |
| Object | `asset` is required. Optional fields are `name`, `pose`, `animation`, `timeline`, `collider`, `hover`, `tap`, `drag`, and `resize`. |
| Pose | `x`, `y`, and `z` use Explore's local workspace coordinates. `yaw` is in degrees around Y. `scale` is a uniform multiplier. Defaults are a centered placement at the floor, yaw 0, and the asset's default scale. |
| Animation | `clip` is required. `loop` defaults to true. `playing` defaults to true for an explicit clip without a timeline and false with a timeline. With the entire block omitted a character holds its default clip. |
| Timeline | `points` contains 1–12 entries. `autoplay` defaults to true. `loop` defaults to false. A one-point timeline requires a waypoint clip. |
| Point | `time` is cumulative travel seconds. Start at 0 and advance by 0.1–30 seconds per segment, with a maximum of 120 travel seconds. Optional `x`, `y`, `z`, `yaw`, and `scale` each inherit the object's pose. An optional `clip` plays once at arrival, including on the final point. |
| Transition | An optional `transition` on a point controls travel to the following point. It accepts `easing` (`Smooth` by default or `Linear`) and an optional `clip` and `loop` (true by default). |
| Inputs | `hover`, `drag`, and `resize` default to false. `tap` accepts `None`, `Bounce`, `Spin`, or `Pulse`. `collider` accepts `None`, `Box`, or `Sphere`. Enabled inputs default to a Box collider and require a collider. |

Names are single lines up to 64 characters. The app assigns object IDs from the array order. Explore fits objects within its volume and snaps waypoints to the workspace grid. Leave clearance around large models and moving limbs. A waypoint's one-shot duration comes from the asset and adds to the playhead independently of travel. The outgoing travel clip starts after that waypoint clip finishes.

## Build-specific discovery

The [saved capability profile](../assets/workspace-capabilities.json) is the default authoring source. [`workspace_info.py`](../scripts/workspace_info.py) reads it locally and can filter by asset ID. Use `--device` to verify the profile against a new or updated installation. The profile has its own `profileVersion`. Save scenes using the workspace fields above.

Keep profiles tied to an exact APK SHA-256 and version code. To publish a profile for another build, record its shipped catalogue and clip timings, measure its fitted layout sizes from native `ASSET_READY` logs, and list any unlock conditions. Pass the profile explicitly with `--profile`. Unknown builds return version information with an `unverified` status until a matching profile is available.

## Assets and clips

- Always-listed assets include `mentor`, `ball`, `cube`, `arch`, `ramp`, `bag`, `desk`, `chair`, `monitor`, `keyboard`, and `pad`.
- `girl` and `original-girl` require their normal Explore unlocks on the target.
- Only character assets accept clip fields. Use exact `BuildAnimationClip` enum names, such as Mentor's `Wave`, `Walk`, and `Celebrate`. Confirm a clip against the selected rig in the Explore Animation panel or the app's animation catalogue. Source GLB names and UI display labels can differ from the enum name.
- Use the saved capability profile for catalogue identifiers, and check the target’s Explore library for unlock availability.
