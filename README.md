# Bloom

A Hangman variant. Guess letters to complete the hidden word before you run
out of attempts; each correct letter opens a 3D flower a little further,
and a full house makes it bloom.

Built as a static site: plain HTML/CSS/JS, [three.js](https://threejs.org/)
loaded from a CDN via an import map, a single `.glb` flower model, and a
handful of image/audio assets. No build step, no dependencies to install.

## Running it locally

Browsers block `file://` module imports and texture loads, so serve the
folder over HTTP:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000` in a browser.

## How the flower is generated (Blender)

`flower.glb` is modeled and rigged in Blender, then exported with the glTF
exporter. The game code (`index.html`) expects specific conventions from the
export, so if you're re-generating the model, keep these:

- **Mesh names matter.** Objects are matched by prefix when the model loads:
  `Petals*` for the petal mesh, `Stamens*` for the stamens, `Tendrils*` for
  the glowing tendrils, and `Stem*` / `Leaves*` for the stem and leaves.
  Name your Blender objects accordingly before export.
- **Bloom stages are shape keys.** The opening animation is driven by morph
  targets (Blender shape keys) on the petal, stamen, and tendril meshes —
  a sequence of poses from closed bud to fully open. Export with "Shape
  Keys" enabled in the glTF exporter; the game blends between them at
  runtime based on guessing progress (`setBloom()` in `index.html`).
- **Vertex colors on the petals** are read by the game's petal material
  (`vertexColors: true`), so bake or paint any base coloring you want onto
  vertex colors rather than relying purely on a texture.
- Export format: **glTF Binary (.glb)**, since that's what `GLTFLoader`
  fetches (`flower.glb`).

The stone/leaf UI buttons under `stones/` (resting + "lit" pairs) are also
rendered out of Blender as two-state PNGs, cross-faded in CSS on hover/select.

## Asset sizes

- `flower.glb` — 1.2 MB
- `background.jpeg` — 168 KB

Both are small enough as-is; no compression needed before deploying.
