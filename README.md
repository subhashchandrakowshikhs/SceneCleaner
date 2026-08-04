# Scene Cleaner

A beginner-friendly Blender add-on that scans scenes and performs controlled
cleanup operations.

## Features

### Scan-only checks

- Empty objects
- Hidden objects
- Common default Blender names
- Unapplied transforms
- Empty material slots
- Meshes without materials

### Cleanup operations

Enabled by default:

- Remove Empty objects
- Remove empty material slots
- Purge orphan data

Disabled by default:

- Delete hidden objects
- Apply transforms
- Rename default objects

## Installation

1. Keep the `scene_cleaner` folder intact.
2. Compress the folder as `scene_cleaner.zip`.
3. Open Blender.
4. Go to `Edit > Preferences > Add-ons`.
5. Click the add-on installation control.
6. Select `scene_cleaner.zip`.
7. Enable `Scene Cleaner`.
8. Open the 3D Viewport.
9. Press `N`.
10. Open the `Scene Cleaner` tab.

In newer Blender versions, add-ons may appear under the Extensions section of
Preferences. Use the local installation option and select the ZIP file.

## Safe testing

Create a separate Blender file called:

`scene_cleaner_test.blend`

Add:

- Three cubes
- One Empty
- One hidden object
- One scaled object with scale not applied
- One mesh with an empty material slot

Run `Scan Scene` before running `Clean Scene`.

## Important warning

Save the Blender file before cleanup.

`Delete Hidden Objects` and `Apply Transforms` can change the scene in ways you
may not want. They are disabled by default.
