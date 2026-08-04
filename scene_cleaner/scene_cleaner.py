import re

import bpy

from .scene_scanner import has_default_name


def remove_empty_objects(scene):
    """Delete Blender objects whose type is EMPTY."""
    targets = [obj for obj in scene.objects if obj.type == "EMPTY"]

    for obj in targets:
        bpy.data.objects.remove(obj, do_unlink=True)

    return len(targets)


def remove_hidden_objects(scene):
    """Delete objects hidden in the viewport or render."""
    targets = [
        obj for obj in scene.objects
        if obj.hide_viewport or obj.hide_render
    ]

    for obj in targets:
        bpy.data.objects.remove(obj, do_unlink=True)

    return len(targets)


def remove_empty_material_slots(scene):
    """
    Remove only material slots whose material value is None.

    Slots are removed from the end toward the beginning so indexes do not shift
    before the next removal.
    """
    removed = 0

    for obj in scene.objects:
        if obj.type != "MESH" or obj.data is None:
            continue

        materials = obj.data.materials

        for index in range(len(materials) - 1, -1, -1):
            if materials[index] is None:
                materials.pop(index=index)
                removed += 1

    return removed


def make_unique_name(base_name):
    """Create an object name that does not already exist."""
    if base_name not in bpy.data.objects:
        return base_name

    number = 1
    while True:
        candidate = f"{base_name}_{number:03d}"
        if candidate not in bpy.data.objects:
            return candidate
        number += 1


def rename_default_objects(scene):
    """Rename common default Blender object names using object types."""
    renamed = 0

    type_names = {
        "MESH": "Mesh",
        "EMPTY": "Empty",
        "CAMERA": "Camera",
        "LIGHT": "Light",
        "CURVE": "Curve",
        "FONT": "Text",
        "ARMATURE": "Armature",
    }

    for obj in scene.objects:
        if not has_default_name(obj):
            continue

        base_name = type_names.get(obj.type, "Object")
        obj.name = make_unique_name(base_name)
        renamed += 1

    return renamed


def apply_all_transforms(scene, context):
    """
    Apply location, rotation, and scale.

    Blender operators require an active object and Object Mode, so selection is
    saved and restored after processing.
    """
    original_active = context.view_layer.objects.active
    original_selected = list(context.selected_objects)
    original_mode = context.mode

    applied = 0
    supported_types = {
        "MESH", "CURVE", "SURFACE", "FONT", "META", "ARMATURE",
    }

    try:
        if context.object and context.object.mode != "OBJECT":
            bpy.ops.object.mode_set(mode="OBJECT")

        bpy.ops.object.select_all(action="DESELECT")

        for obj in list(scene.objects):
            if obj.type not in supported_types:
                continue

            if obj.library is not None:
                continue

            obj.hide_set(False)
            obj.select_set(True)
            context.view_layer.objects.active = obj

            try:
                bpy.ops.object.transform_apply(
                    location=True,
                    rotation=True,
                    scale=True,
                )
                applied += 1
            except RuntimeError:
                # Some linked, protected, or context-dependent objects cannot
                # have transforms applied. Skip them instead of stopping.
                pass
            finally:
                obj.select_set(False)

    finally:
        for obj in original_selected:
            if obj.name in bpy.data.objects:
                obj.select_set(True)

        if original_active and original_active.name in bpy.data.objects:
            context.view_layer.objects.active = original_active

    return applied


def purge_orphan_data():
    """
    Remove unused Blender data-blocks recursively.

    bpy.data.orphans_purge is preferred because it does not depend on an
    Outliner editor being open.
    """
    try:
        result = bpy.data.orphans_purge(
            do_local_ids=True,
            do_linked_ids=True,
            do_recursive=True,
        )

        if isinstance(result, int):
            return result

        return 0
    except (AttributeError, TypeError):
        # Fallback for Blender versions with a different signature.
        try:
            result = bpy.data.orphans_purge(do_recursive=True)
            return result if isinstance(result, int) else 0
        except Exception:
            return 0
