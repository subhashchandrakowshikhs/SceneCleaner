bl_info = {
    "name": "Scene Cleaner",
    "author": "Your Name",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "3D Viewport > Sidebar > Scene Cleaner",
    "description": "Scan a Blender scene and perform controlled cleanup operations",
    "category": "Scene",
}

import bpy

from .properties import SceneCleanerProperties
from .operators import (
    SCENECLEANER_OT_scan_scene,
    SCENECLEANER_OT_clean_scene,
)
from .panel import SCENECLEANER_PT_main_panel


classes = (
    SceneCleanerProperties,
    SCENECLEANER_OT_scan_scene,
    SCENECLEANER_OT_clean_scene,
    SCENECLEANER_PT_main_panel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.scene_cleaner = bpy.props.PointerProperty(
        type=SceneCleanerProperties
    )


def unregister():
    if hasattr(bpy.types.Scene, "scene_cleaner"):
        del bpy.types.Scene.scene_cleaner

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
