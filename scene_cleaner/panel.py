import bpy
from bpy.types import Panel


class SCENECLEANER_PT_main_panel(Panel):
    bl_label = "Scene Cleaner"
    bl_idname = "SCENECLEANER_PT_main_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Scene Cleaner"

    def draw(self, context):
        layout = self.layout
        properties = context.scene.scene_cleaner

        scan_box = layout.box()
        scan_box.label(text="Scene Analysis", icon="VIEWZOOM")
        scan_box.operator(
            "scene_cleaner.scan_scene",
            text="Scan Scene",
            icon="FILE_REFRESH",
        )

        results = scan_box.column(align=True)
        results.label(text=f"Empty Objects: {properties.empty_objects}")
        results.label(text=f"Hidden Objects: {properties.hidden_objects}")
        results.label(text=f"Default Names: {properties.default_names}")
        results.label(
            text=f"Unapplied Transforms: "
                 f"{properties.unapplied_transforms}"
        )
        results.label(
            text=f"Empty Material Slots: "
                 f"{properties.empty_material_slots}"
        )
        results.label(
            text=f"Meshes Without Material: "
                 f"{properties.mesh_objects_without_material}"
        )

        scan_box.label(text=properties.last_scan_message, icon="INFO")

        cleanup_box = layout.box()
        cleanup_box.label(text="Cleanup Options", icon="BRUSH_DATA")

        safe_column = cleanup_box.column(align=True)
        safe_column.label(text="Safer Operations")
        safe_column.prop(properties, "remove_empty_objects")
        safe_column.prop(properties, "remove_empty_material_slots")
        safe_column.prop(properties, "purge_orphan_data")

        destructive_column = cleanup_box.column(align=True)
        destructive_column.label(
            text="Review Before Enabling",
            icon="ERROR",
        )
        destructive_column.prop(properties, "delete_hidden_objects")
        destructive_column.prop(properties, "apply_transforms")
        destructive_column.prop(properties, "rename_default_objects")

        cleanup_box.separator()
        cleanup_box.operator(
            "scene_cleaner.clean_scene",
            text="Clean Scene",
            icon="TRASH",
        )

        message_box = layout.box()
        message_box.label(text="Last Cleanup", icon="CHECKMARK")
        message_box.label(text=properties.last_cleanup_message)
