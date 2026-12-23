shader_type sky;
uniform vec3 sun_dir=vec3(0.0,.30,-.95);
uniform float low_sun=0.;
uniform float dusk=0.;
uniform float cloud_cover=0.;
void sky(){
    float h=max(0.,EYEDIR.y);
    float horizon=exp(-h*6.0);
    float toward=max(dot(normalize(vec3(EYEDIR.x,0.,EYEDIR.z)+vec3(0.00001,0.,0.)),normalize(vec3(sun_dir.x,0.,sun_dir.z))),0.);
    vec3 top=mix(vec3(.35,.62,.77),vec3(.19,.30,.48),low_sun);
    top=mix(top,vec3(.15,.22,.39),dusk);
    vec3 bottom=mix(vec3(.72,.82,.84),vec3(.75,.47,.32),low_sun);
    bottom=mix(bottom,vec3(.66,.39,.33),dusk);
    vec3 c=mix(top,bottom,horizon);
    c=mix(c,vec3(.60,.65,.70),cloud_cover*.60);
    // Sparse, thin painted clouds, intentionally not a physical cloud model.
    float x=EYEDIR.x;
    float band1=exp(-pow((h-(.092+.006*sin(x*14.)))/.007,2.0))*smoothstep(.15,.36,sin(x*8.+.2));
    float band2=exp(-pow((h-(.178+.005*sin(x*23.)))/.009,2.0))*smoothstep(.27,.52,sin(x*5.-1.0));
    c=mix(c,vec3(.73,.44,.36),max(band1,band2)*.19*low_sun);
    float a=max(dot(EYEDIR,sun_dir),0.);
    float halo=pow(a,50.)*.28+pow(a,400.)*.20;
    c+=vec3(.40,.20,.05)*halo*low_sun*(1.-cloud_cover);
    // A slightly enlarged stylized disk; actual horizon occlusion is geometric.
    float disk=smoothstep(.99930,.99944,a);
    c=mix(c,mix(vec3(1.0,.97,.85),vec3(1.0,.84,.53),low_sun),disk*(1.-cloud_cover));
    COLOR=c;
}
