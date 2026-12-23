shader_type spatial;
render_mode unshaded,cull_disabled;
uniform vec3 water_gain=vec3(.43,.51,.69);
uniform vec3 horizon_color=vec3(.54,.43,.39);
uniform vec3 sun_dir=vec3(0.,.30,-.95);
uniform float sun_strength=1.;
uniform float seconds=0.;
varying vec3 world;
void vertex(){world=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;}
float grain(vec2 n){return fract(sin(dot(n,vec2(17.21,53.13)))*43758.5453);}
void fragment(){
    vec2 d=world.xz-CAMERA_POSITION_WORLD.xz;
    float dist=length(d);
    float horizon=smoothstep(30.,450.,dist);
    vec2 p=floor(world.xz*18.)/18.;
    float ripple=sin(p.y*9.+p.x*.72+seconds*2.3)+.43*sin(p.x*2.3+p.y*4.1-seconds*.7);
    vec3 c=(vec3(.23,.45,.56)+vec3(.018,.029,.031)*(ripple+.5*grain(p))*(1.-horizon))*water_gain;
    c=mix(c,horizon_color,horizon*.75);
    vec2 toward=normalize(vec2(sun_dir.x,sun_dir.z));
    float line=max(dot(normalize(d),toward),0.);
    float glint=pow(line,90.)*smoothstep(.78,1.15,ripple)*(.65+.35*grain(floor(p*vec2(2.,3.))))*(1.-horizon*.5);
    c=mix(c,vec3(.96,.73,.43),glint*.72*sun_strength);
    ALBEDO=c;
}
