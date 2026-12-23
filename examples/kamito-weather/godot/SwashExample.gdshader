shader_type spatial;
render_mode unshaded,cull_disabled;
uniform vec3 weather_sand_gain=vec3(1.);
uniform vec3 weather_water_gain=vec3(1.);
uniform vec3 weather_deep_gain=vec3(1.);
uniform float weather_highlight_mix=0.;
uniform vec3 weather_foam_gain=vec3(1.);
uniform float weather_water_gray=0.;
uniform float weather_glint=1.;
uniform vec2 west_sun_direction=vec2(0.,-1.);
uniform float west_sun_strength=0.;
uniform float seconds=0.;
varying vec3 world;
void vertex(){world=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;}
vec3 weather_water(vec3 c,float deep){
    float lum=dot(c,vec3(.2126,.7152,.0722));
    vec3 graded=mix(c,vec3(lum),weather_water_gray)*mix(weather_water_gain,weather_deep_gain,deep);
    return mix(graded,c*weather_foam_gain,weather_highlight_mix*smoothstep(.66,.94,lum));
}
// A simplified procedural shoreline used only to exercise the actual controller.
void fragment(){
    vec2 p=world.xz;
    float front=-2.+.35*sin(p.x*1.6+seconds*1.4)+.85*sin(seconds*.85);
    float depth=smoothstep(0.,4.,front-p.y);
    float coverage=smoothstep(-.15,.23,front-p.y)*mix(.49,1.,depth);
    float damp=1.-smoothstep(front+.1,front+1.5,p.y);
    vec3 sand=vec3(.68,.52,.37)*(1.-.20*damp);
    float prints=0.;
    for(int i=0;i<5;i++){
        vec2 center=vec2(-9.3+float(i)*.38,-.4+float(i%2)*.15);
        prints=max(prints,(1.-smoothstep(.07,.09,length((p-center)*vec2(1.,1.25))))*(1.-coverage));
    }
    sand=mix(sand,sand*vec3(.52,.51,.52),prints*.89);
    vec3 water=mix(vec3(.438,.622,.531),vec3(.23,.45,.56),depth);
    float ribbon=pow(max(dot(normalize(p-CAMERA_POSITION_WORLD.xz),normalize(west_sun_direction)),0.),55.);
    float ripple=smoothstep(.8,1.,sin(p.y*14.+p.x*.5+seconds*2.2));
    water=mix(water,vec3(1.,.82,.48),ripple*ribbon*west_sun_strength*weather_glint*.38);
    vec3 paint=mix(sand*weather_sand_gain,weather_water(water,depth),coverage);
    float foam=(1.-smoothstep(.025,.16,abs(p.y-front)))*.82;
    ALBEDO=mix(paint,vec3(.99,.99,.91)*weather_foam_gain,foam);
}
