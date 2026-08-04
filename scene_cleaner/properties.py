import bpy
from bpy.props import BoolProperty, IntProperty, StringProperty
from bpy.types import PropertyGroup


class SceneCleanerProperties(PropertyGroup):
    # Scan results
    empty_objects: IntProperty(name="Empty Objects", default=0)
    hidden_objects: IntProperty(name="Hidden Objects", default=0)
    default_names: IntProperty(name="Default Names", default=0)
    unapplied_transforms: IntProperty(name="Unapplied Transforms", default=0)
    empty_material_slots: IntProperty(name="Empty Material Slots", default=0)
    mesh_objects_without_material: IntProperty(
        name="Meshes Without Material",
        default=0,
    )

    # Cleanup settings
    remove_empty_objects: BoolProperty(
        name="Remove Empty Objects",
        description="Delete objects whose Blender object type is Empty",
        default=True,
    )

    remove_empty_material_slots: BoolProperty(
        name="Remove Empty Material Slots",
        description="Remove material slots that contain no material",
        default=True,
    )

    purge_orphan_data: BoolProperty(
        name="Purge Orphan Data",
        description="Remove unused data-blocks not referenced by the scene",
        default=True,
    )

    delete_hidden_objects: BoolProperty(
        name="Delete Hidden Objects",
        description="Delete objects hidden in the viewport or render",
        default=False,
    )

    apply_transforms: BoolProperty(
        name="Apply Transforms",
        description="Apply location, rotation, and scale to supported objects",
        default=False,
    )

    rename_default_objects: BoolProperty(
        name="Rename Default Objects",
        description="Replace common default names with type-based names",
        default=False,
    )

    # Last operation information
    last_scan_message: StringProperty(
        name="Last Scan",
        default="Scene has not been scanned yet.",
    )

    last_cleanup_message: StringProperty(
        name="Last Cleanup",
        default="No cleanup has been performed yet.",
    )
