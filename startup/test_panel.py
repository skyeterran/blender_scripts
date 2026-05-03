import bpy

bl_info = {
    'name': 'Test Panel',
    'author': 'Skye Terran',
    'version': (0, 0, 1),
    'blender': (5, 1, 0),
    'location': '3D Viewport > Sidebar > SkyeTools',
    'description': 'Test tools',
    'category': 'Development',
}

class SmoothBall(bpy.types.Operator):
    bl_idname = 'mesh.primitive_smooth_ball_add'
    bl_label = 'Add Smooth Ball'
    bl_options = {'REGISTER', 'UNDO'}

    subdivisions: bpy.props.IntProperty(name='Subdivisions', min=1, max=6, default=4)

    def execute(self, context):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=self.subdivisions)
        bpy.ops.object.shade_smooth()
        return {'FINISHED'}

class TestPanel(bpy.types.Panel):
    bl_space_type = 'VIEW_3D' 
    bl_region_type = 'UI'
    bl_category = 'SkyeTools'
    bl_label = 'SkyeTools'

    def draw(self, context):
        row = self.layout.row()
        row.operator('mesh.primitive_smooth_ball_add', text='Add Smooth Ball')
        row = self.layout.row()
        row.operator('object.shade_smooth', text='Shade Smooth')


def register():
    bpy.utils.register_class(SmoothBall)
    bpy.utils.register_class(TestPanel)


def unregister():
    bpy.utils.unregister_class(SmoothBall)
    bpy.utils.unregister_class(TestPanel)


if __name__ == '__main__':
    register()