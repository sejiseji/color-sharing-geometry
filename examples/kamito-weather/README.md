# Implementation example: daylight to sunset in a harbor town

[日本語](README.ja.md)

An original game prototype using the shared-state idea of Color Sharing Geometry for color control. Cloud cover and solar elevation are shared inputs; sand, shallow and deep water, foam, sky, and conventional scene lighting have different authored color responses.

![After sunset, corrected wet sand](media/wet-sand-after.png)

## Actual game footage

- [Normal gameplay camera, 24 s (MP4)](media/coast-normal.mp4)
- [Horizon camera, 24 s (MP4)](media/coast-horizon.mp4)
- [Wet sand and footprints before](media/wet-sand-before.png) / [after correction](media/wet-sand-after.png)

Captured in Godot, 1168×540 at 30 fps. The stylized solar path is an illustrative equinox at latitude 35° N, not a dated ephemeris. Three seconds of daytime, 15 seconds of advancing hour angle, then six seconds after sunset; wave time advances normally.

## Code

[WeatherPalette.gd](godot/WeatherPalette.gd), [sky](godot/WestSunsetSky.gdshader), and [far sea](godot/WestSunsetFarSea.gdshader) are taken from the actual prototype (only a controller comment was corrected).

The unshaded swash layer previously retained too much brightness after sunset. Dampness and footprint pigmentation remain relative to the sand base, before applying the sand's weather-dependent gain and compositing with water:

```glsl
sand *= 1.0 - .20 * damp;
sand = mix(sand, sand * vec3(.52,.51,.52), stamp * .89);
vec3 paint = mix(sand * weather_sand_gain,
                 weather_water(water, depth), coverage);
```

Excerpt from the game shader; not standalone. The actual game's footprint lifetime and washing behavior stay unchanged. The dog pawprint fallback on exposed sand also receives scene lighting.

## Run the asset-free example

Open [godot/project.godot](godot/project.godot) in Godot 4.8. F6 cycles clear, cloudy, evening, and post-sunset; F7 toggles uniform versus material-specific gains. The educational scene uses a simplified procedural shoreline and illustrative marks, not the game world or its assets.

```sh
godot --headless --path godot -- --check
```

## Evidence and limits

The actual game was rendered at five solar elevations (48, 30, 18, 5, −3 degrees) and four wave states, before and after the sand adjustment. Five prints were generated through the game's step accumulator; the wave-wash check removed a print on contact. Both videos use the same [720-frame timing log](evidence/sunset-timing.json) (frame, elevation, XYZ sun direction, direct-light energy, wave time, hour angle in radians).

An [earlier palette benchmark](evidence/earlier-palette-benchmark.json) on a Mac M4 Pro at a fixed camera, 70 samples per condition, measured median draw-wait time of 2.790 ms (uniform) vs 2.833 ms (role-specific), p95 4.842 vs 4.836 ms. This predates the sunset and wet-sand changes; it is neither a GPU-only measurement nor a full-game performance or speedup claim.

This example uses conventional rendering and manually tuned gains. It borrows the shared-state/material-response concept, not an optimization of geometric sharing cost. No novelty or superiority over existing palette/shader workflows, perceptual advantage, or physical optical accuracy is established. The solar relation is conventional: [US Naval Observatory](https://aa.usno.navy.mil/faq/alt_az). The full game and raw game assets are not distributed. The repository's existing licensing status is unchanged.
