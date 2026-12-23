extends RefCounted
# Artistic palette controller. Shared inputs are cloud cover and sun elevation.
# No optics simulation, phase synchronization, or new mathematical theory.
# Neutral gains preserve the original sea palette; the solar direction follows the chosen equinox.
# Illustrative equinox at 35 degrees north (not today's ephemeris).
# World +X north, -Z west (sea); one afternoon hour angle controls both angles.
const SOLAR_LATITUDE:=0.6108652381980153
static func hour_for_elevation(elevation:float)->float:
    return acos(clampf(sin(deg_to_rad(elevation))/cos(SOLAR_LATITUDE),-1.,1.))
static func elevation_for_hour(hour:float)->float:
    return rad_to_deg(asin(cos(SOLAR_LATITUDE)*cos(hour)))
static func solar_direction(elevation:float)->Vector3:
    var h:=hour_for_elevation(elevation)
    return Vector3(-sin(SOLAR_LATITUDE)*cos(h),cos(SOLAR_LATITUDE)*cos(h),-sin(h))
const PRESETS:=[Vector2(0.,48.),Vector2(1.,48.),Vector2(0.,18.),Vector2(0.,-3.)]
var stage:Node3D
var environment:Environment
var sun:DirectionalLight3D
var sea:ShaderMaterial
var sunset_sky:ShaderMaterial
var far_sea:ShaderMaterial
var original:Dictionary={}
var target:=PRESETS[0]
var current:=PRESETS[0]
var preset:=0
var coordinated:=true
var dirty:=true
var f6_held:=false
var f7_held:=false
var updates:=0
func bind(world:Node3D,water:ShaderMaterial)->void:
    if is_instance_valid(stage) and stage==world and sea==water:return
    stage=world
    sea=water
    for node in world.get_children():
        if node is WorldEnvironment:environment=node.environment
        elif node is DirectionalLight3D:sun=node
    assert(environment!=null and sun!=null and sea!=null)
    original={"sky":environment.background_color,"ambient":environment.ambient_light_color,
        "ambient_energy":environment.ambient_light_energy,"sun":sun.light_color,
        "sun_energy":sun.light_energy,"rotation":sun.rotation_degrees,"blur":sun.shadow_blur}
    # A horizon-only render surface, beyond every walkable/fishing zone.
    # No collisions or world interaction. The nearshore shader stays intact.
    var sky:=Sky.new()
    sunset_sky=ShaderMaterial.new()
    sunset_sky.shader=preload("res://WestSunsetSky.gdshader")
    sky.sky_material=sunset_sky
    sky.process_mode=Sky.PROCESS_MODE_REALTIME
    environment.sky=sky
    environment.background_mode=Environment.BG_SKY
    var mesh:=MeshInstance3D.new()
    mesh.name="WestSunsetHorizonSea"
    var plane:=PlaneMesh.new();plane.size=Vector2(2000.,1600.)
    mesh.mesh=plane;mesh.position=Vector3(-8.5,-1.342,-821.)
    mesh.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    far_sea=ShaderMaterial.new();far_sea.shader=preload("res://WestSunsetFarSea.gdshader")
    mesh.material_override=far_sea;world.add_child(mesh)
    dirty=true
func set_preset(i:int)->void:
    preset=posmod(i,PRESETS.size())
    target=PRESETS[preset]
func step(dt:float)->void:
    var f6:=Input.is_physical_key_pressed(KEY_F6)
    var f7:=Input.is_physical_key_pressed(KEY_F7)
    if f6 and not f6_held:set_preset(preset+1)
    if f7 and not f7_held:coordinated=not coordinated;dirty=true
    f6_held=f6;f7_held=f7
    if current.distance_to(target)>.001:
        current=Vector2(move_toward(current.x,target.x,dt*.42),move_toward(current.y,target.y,dt*12.))
        dirty=true
    elif current!=target:
        current=target;dirty=true
    if dirty:
        apply(current.x,current.y,coordinated)
        dirty=false
func apply(cloud:float,elevation:float,material_specific:bool)->void:
    cloud=clampf(cloud,0.,1.)
    elevation=clampf(elevation,-3.,48.)
    var low:=clampf((48.-elevation)/30.,0.,1.)
    var dusk:=1.-smoothstep(-1.5,18.,elevation)
    # Same conventional ambient/directional light for both A/B variants.
    environment.background_color=(original.sky as Color).lerp(Color("#d7b29b"),low).lerp(Color("#b3c0c8"),cloud)
    environment.ambient_light_color=(original.ambient as Color).lerp(Color("#d2c6c2"),low).lerp(Color("#d5e2e8"),cloud)
    environment.ambient_light_energy=lerpf(lerpf(float(original.ambient_energy),.49,low),.60,cloud)
    sun.light_color=(original.sun as Color).lerp(Color("#ffc58d"),low).lerp(Color("#e8eef2"),cloud)
    sun.light_energy=lerpf(lerpf(float(original.sun_energy),.86,low),.34,cloud)
    var expected_dir:=solar_direction(elevation)
    sun.rotation_degrees=Vector3(-elevation,rad_to_deg(atan2(expected_dir.x,expected_dir.z)),0.)
    assert(sun.global_basis.z.dot(expected_dir)>.99999)
    sun.light_energy*=smoothstep(-.7,14.,elevation)
    environment.ambient_light_color=environment.ambient_light_color.lerp(Color("#aab7dc"),dusk*.62)
    environment.ambient_light_energy*=lerpf(1.,.75,dusk)
    var sun_dir:=sun.global_basis.z.normalized()
    sunset_sky.set_shader_parameter("sun_dir",sun_dir)
    sunset_sky.set_shader_parameter("low_sun",low)
    sunset_sky.set_shader_parameter("dusk",dusk)
    sunset_sky.set_shader_parameter("cloud_cover",cloud)
    sun.shadow_blur=lerpf(float(original.blur),1.4,cloud)
    var white:=Vector3.ONE
    # A: uniform gain for sea, sand and foam. B: same weather state,
    # artist-authored independent palette responses for each material.
    var uniform_gain:=white.lerp(Vector3(.99,.88,.77),low).lerp(Vector3(.85,.88,.93),cloud)
    var sand_gain:=white.lerp(Vector3(.99,.88,.76),low).lerp(Vector3(.87,.89,.93),cloud)
    # The transparent swash mesh is unshaded, so its painted sand must
    # follow the beach illumination explicitly. Calibrated against the
    # opaque beach at the same camera/time; keep neutral daylight exact.
    sand_gain*=white.lerp(Vector3(.83,.87,.93),low)
    sand_gain*=white.lerp(Vector3(.64,.72,.83),dusk)
    var water_gain:=white.lerp(Vector3(.72,.78,.87),low).lerp(Vector3(.82,.87,.91),cloud)
    var deep_gain:=white.lerp(Vector3(.43,.51,.69),low).lerp(Vector3(.82,.87,.91),cloud)
    deep_gain*=lerpf(1.,.75,dusk)
    water_gain*=lerpf(1.,.81,dusk)
    var foam_gain:=white.lerp(Vector3(1.0,.92,.79),low).lerp(Vector3(.88,.92,.95),cloud)
    sea.set_shader_parameter("weather_sand_gain",sand_gain if material_specific else uniform_gain)
    sea.set_shader_parameter("weather_water_gain",water_gain if material_specific else uniform_gain)
    sea.set_shader_parameter("weather_deep_gain",deep_gain if material_specific else uniform_gain)
    sea.set_shader_parameter("weather_highlight_mix",low*(1.-cloud)*.82 if material_specific else 0.)
    sea.set_shader_parameter("weather_foam_gain",foam_gain if material_specific else uniform_gain)
    sea.set_shader_parameter("weather_water_gray",cloud*.12 if material_specific else 0.)
    sea.set_shader_parameter("weather_glint",lerpf(1.,1.12,low)*(1.-.75*cloud)*lerpf(1.,.35,dusk))
    sea.set_shader_parameter("west_sun_direction",Vector2(sun_dir.x,sun_dir.z))
    sea.set_shader_parameter("west_sun_strength",low*(1.-cloud)*smoothstep(-.8,5.,elevation))
    far_sea.set_shader_parameter("water_gain",deep_gain if material_specific else uniform_gain)
    far_sea.set_shader_parameter("horizon_color",Vector3(.65,.75,.80).lerp(Vector3(.53,.39,.34),low).lerp(Vector3(.29,.33,.42),dusk))
    far_sea.set_shader_parameter("sun_dir",sun_dir)
    far_sea.set_shader_parameter("sun_strength",low*(1.-cloud)*smoothstep(-.8,5.,elevation))
    updates+=1
