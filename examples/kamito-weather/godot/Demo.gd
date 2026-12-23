extends Node3D
# This is an asset-free educational scene, not the game shown in the videos.
var weather=preload("res://WeatherPalette.gd").new()
var swash:ShaderMaterial
var seconds:=0.
func plane(size:Vector2,at:Vector3,material:Material)->void:
    var n:=MeshInstance3D.new()
    var m:=PlaneMesh.new()
    m.size=size
    n.mesh=m;n.position=at;n.material_override=material
    add_child(n)
func _ready()->void:
    var e:=WorldEnvironment.new()
    e.environment=Environment.new()
    e.environment.background_color=Color("#a6c4d6")
    e.environment.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    e.environment.ambient_light_color=Color("#fff5da")
    e.environment.ambient_light_energy=.43
    add_child(e)
    var sun:=DirectionalLight3D.new()
    sun.light_color=Color("#fff3df");sun.light_energy=.87
    sun.shadow_enabled=true
    add_child(sun)
    var sand:=StandardMaterial3D.new();sand.albedo_color=Color("#b69675")
    sand.roughness=1.
    plane(Vector2(50.,14.),Vector3(-8.5,-1.36,5.),sand)
    swash=ShaderMaterial.new();swash.shader=preload("res://SwashExample.gdshader")
    plane(Vector2(50.,22.),Vector3(-8.5,-1.33,-10.),swash)
    var cam:=Camera3D.new()
    add_child(cam);cam.current=true;cam.far=2500.
    cam.look_at_from_position(Vector3(-8.5,1.2,7.),Vector3(-8.5,-1.5,-16.))
    weather.bind(self,swash);weather.step(0.)
    if "--check" in OS.get_cmdline_user_args():
        for state:Vector2 in weather.PRESETS:
            weather.apply(state.x,state.y,true)
            assert(weather.sun.global_basis.z.is_normalized())
            var gain:Vector3=swash.get_shader_parameter("weather_sand_gain")
            assert(gain.x>0. and gain.y>0. and gain.z>0.)
            if state==Vector2(0.,48.):assert(gain.is_equal_approx(Vector3.ONE))
            if state==Vector2(0.,-3.):assert(gain.x<.60 and gain.y<.65 and gain.z<.65)
        print("WEATHER_DEMO_CHECK PASS")
        get_tree().quit()
func _process(dt:float)->void:
    seconds+=dt;weather.step(dt)
    swash.set_shader_parameter("seconds",seconds)
    weather.far_sea.set_shader_parameter("seconds",seconds)
