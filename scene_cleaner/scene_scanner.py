import re
from dataclasses import dataclass

import bpy


DEFAULT_NAME_PATTERN = re.compile(
    r"^(Cube|Sphere|Icosphere|Cylinder|Cone|Torus|Plane|Suzanne|"
    r"Empty|Camera|Light|Text|Curve|BezierCurve|Circle)"
    r"(\.\d{3})?$"
)

TRANSFORM_TOLERANCE = 0.0001


@dataclass
class ScanResult:
    empty_objects: int = 0
    hidden_objects: int = 0
    default_names: int = 0
    unapplied_transforms: int = 0
    empty_material_slots: int = 0
    mesh_objects_without_material: int = 0


def has_unapplied_transform(obj):
    """Return True when location, rotation, or scale differs from defaults."""
    location_changed = any(
        abs(value) > TRANSFORM_TOLERANCE for value in obj.location
    )

    rotation_changed = any(
        abs(value) > TRANSFORM_TOLERANCE for value in obj.rotation_euler
    )

    scale_changed = any(
        abs(value - 1.0) > TRANSFORM_TOLERANCE for value in obj.scale
    )

    return location_changed or rotation_changed or scale_changed


def has_default_name(obj):
    """Return True for common Blender-generated object names."""
    return bool(DEFAULT_NAME_PATTERN.match(obj.name))


def count_empty_material_slots(obj):
    """Count material slots that do not contain a material."""
    if obj.type != "MESH":
        return 0

    return sum(1 for slot in obj.material_slots if slot.material is None)


def scan_scene(scene=None):
    """Inspect the current scene without modifying anything."""
    scene = scene or bpy.context.scene
    result = ScanResult()

    for obj in scene.objects:
        if obj.type == "EMPTY":
            result.empty_objects += 1

        if obj.hide_viewport or obj.hide_render:
            result.hidden_objects += 1

        if has_default_name(obj):
            result.default_names += 1

        if has_unapplied_transform(obj):
            result.unapplied_transforms += 1

        if obj.type == "MESH":
            result.empty_material_slots += count_empty_material_slots(obj)

            if len(obj.material_slots) == 0:
                result.mesh_objects_without_material += 1

    return result
