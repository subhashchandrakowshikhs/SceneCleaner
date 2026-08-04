import bpy
from bpy.types import Operator

from .scene_scanner import scan_scene
from .scene_cleaner import (
    apply_all_transforms,
    purge_orphan_data,
    remove_empty_material_slots,
    remove_empty_objects,
    remove_hidden_objects,
    rename_default_objects,
)


def write_scan_result(properties, result):
    properties.empty_objects = result.empty_objects
    properties.hidden_objects = result.hidden_objects
    properties.default_names = result.default_names
    properties.unapplied_transforms = result.unapplied_transforms
    properties.empty_material_slots = result.empty_material_slots
    properties.mesh_objects_without_material = (
        result.mesh_objects_without_material
    )


class SCENECLEANER_OT_scan_scene(Operator):
    bl_idname = "scene_cleaner.scan_scene"
    bl_label = "Scan Scene"
    bl_description = "Inspect the scene without changing it"
    bl_options = {"REGISTER"}

    def execute(self, context):
        properties = context.scene.scene_cleaner
        result = scan_scene(context.scene)

        write_scan_result(properties, result)

        total_issues = (
            result.empty_objects
            + result.hidden_objects
            + result.default_names
            + result.unapplied_transforms
            + result.empty_material_slots
            + result.mesh_objects_without_material
        )

        properties.last_scan_message = (
            f"Scan complete: {total_issues} possible issues found."
        )

        self.report({"INFO"}, properties.last_scan_message)
        return {"FINISHED"}


class SCENECLEANER_OT_clean_scene(Operator):
    bl_idname = "scene_cleaner.clean_scene"
    bl_label = "Clean Scene"
    bl_description = "Run the selected cleanup operations"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        scene = context.scene
        properties = scene.scene_cleaner

        empty_objects_removed = 0
        hidden_objects_removed = 0
        material_slots_removed = 0
        objects_renamed = 0
        transforms_applied = 0
        orphan_blocks_removed = 0

        if properties.remove_empty_objects:
            empty_objects_removed = remove_empty_objects(scene)

        if properties.delete_hidden_objects:
            hidden_objects_removed = remove_hidden_objects(scene)

        if properties.remove_empty_material_slots:
            material_slots_removed = remove_empty_material_slots(scene)

        if properties.rename_default_objects:
            objects_renamed = rename_default_objects(scene)

        if properties.apply_transforms:
            transforms_applied = apply_all_transforms(scene, context)

        if properties.purge_orphan_data:
            orphan_blocks_removed = purge_orphan_data()

        result = scan_scene(scene)
        write_scan_result(properties, result)

        properties.last_cleanup_message = (
            f"Removed {empty_objects_removed} empties, "
            f"{hidden_objects_removed} hidden objects, "
            f"{material_slots_removed} empty material slots; "
            f"renamed {objects_renamed}; "
            f"applied transforms to {transforms_applied}; "
            f"purged {orphan_blocks_removed} orphan data-blocks."
        )

        self.report({"INFO"}, "Scene cleanup completed.")
        return {"FINISHED"}
