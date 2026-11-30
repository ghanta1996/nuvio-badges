# Nuvio Fusion Badges

**91 badges · 10 categories · 88 original graphics + 3 matching language graphics · Neutral gray borders**

Original graphical styling, independent hosting on GitHub, and improved language, Dolby Atmos and channel detection.

## Preview

**4K cinema / lossless audio**

![Cinema badge example](docs/example-cinema.png)

**Streaming / multilingual audio**

![Streaming badge example](docs/example-streaming.png)

These illustrative combinations use the actual bundled artwork, not TV screenshots. Nuvio determines the badges shown for each stream.

## Install

1. Open Nuvio → Settings → Layout → Fusion badge URLs.
2. Import the following URL and select it as active.
3. Enable **Show in player** and choose **Same as stream badges** under Player badges.

```text
https://raw.githubusercontent.com/ghanta1996/nuvio-badges/main/badges.json
```

[Open raw badge JSON](https://raw.githubusercontent.com/ghanta1996/nuvio-badges/main/badges.json) · No local server, credentials or BingeCat API dependency.

## Performance optimized (v2)

For a fresh import, use the versioned manifest:

```text
https://raw.githubusercontent.com/ghanta1996/nuvio-badges/main/badges-v2.json
```

| Metric | Previous | Optimized |
| --- | ---: | ---: |
| Total image payload (91 PNGs) | 505,482 B | 347,536 B |
| Maximum image bounds | 1,332 × 320 px | 384 × 96 px |
| JSON manifest | 53,386 B | 47,662 B |

Image payload reduced by **31.2%**; 18 oversized images were downscaled with Lanczos filtering. Smaller images are recompressed only when decoded pixels are unchanged and the result is smaller. The original artwork is retained in `assets/`, while the served images live in `assets/optimized/`. Content hashes in filenames prevent stale images when artwork changes. All badge rules, groups, styles and ordering are unchanged. GitHub raw HTTP cache policy is controlled by GitHub; actual playback loading speed depends on the client and network.

## Badge gallery

All original PNGs are preserved. TEL, TAM and HIN now use matching outlined white graphical badges. The gallery uses a dark background and neutral gray outlines for visibility in GitHub's light and dark themes.

### Resolution (3)

![Resolution badges](docs/gr.png)

### Release (4)

![Release badges](docs/grl.png)

### Visual (12)

![Visual badges](docs/gv.png)

### Encoder (3)

![Encoder badges](docs/gvc.png)

### Audio (13)

![Audio badges](docs/ga.png)

### Channels (4)

![Channels badges](docs/gc.png)

### Streaming (9)

![Streaming badges](docs/gs.png)

### Special Tags (5)

![Special Tags badges](docs/gst.png)

### Quality (9)

![Quality badges](docs/gq.png)

### Language (29)

![Language badges](docs/gl.png)

## Matching logic

| Category | Detection approach |
| --- | --- |
| Resolution | 2160p / 4K / UHD, 1080p / FHD, 720p |
| Release | Remux, BluRay, WebDL, WebRip |
| Visual | HDR variants, Dolby Vision, IMAX, SDR, combined audio/video markers |
| Encoder | HEVC / x265 / H.265, AVC / x264 / H.264, AV1 |
| Audio | Codec and format tokens; explicit Atmos or JOC required for Atmos |
| Channels | Independent, exact 5.1 and 7.1 matching |
| Streaming | Streaming service identifiers |
| Quality / special tags | Original release heuristics retained |
| Languages | Telugu/TEL, Tamil/TAM, Hindi/HIN; plus-separated tags supported, explicit subtitle suffixes excluded |

### Regression examples

The following are matches for the six customized rules, not the full output of Nuvio's matcher.

| Example metadata | Expected matches |
| --- | --- |
| `[TEL+TAM+HIN]` | `TEL` + `TAM` + `HIN` |
| `Telugu.Subtitles` | None |
| `Dolby Atmos` | `Atmos` |
| `E-AC-3 JOC 5.1` | `Atmos` + `5.1` |
| `TrueHD 7.1 Atmos` | `Atmos` + `7.1` |
| `EAC3 5.1` | `5.1` |
| `5.0` | None |
| `8.1` | None |
| `7.0` | None |

Atmos is not inferred from generic E-AC-3 or TrueHD. Metadata may omit JOC, and the badge does not establish actual HDMI passthrough. Nuvio controls group precedence and player rendering.

## Customize and build

- `pack.json` — editable rules and styles.
- `assets/` — original PNGs and three custom language PNGs.
- `assets-manifest.json` — SHA-256 hashes of all images.
- `badges.json` — generated public import manifest.
- `build.py` — validation and static manifest generator.
- `language_assets.py` — generates the three custom language graphics (macOS Arial Black and ImageMagick).
- `optimize.py` — generates content-addressed, size-limited PNGs (ImageMagick).
- `preview.py` — gallery generator (ImageMagick and Helvetica on macOS).

```sh
python3 optimize.py
python3 build.py --verify
python3 build.py --base-url https://raw.githubusercontent.com/ghanta1996/nuvio-badges/main
cp dist/badges.json badges.json
# For a new release, publish a new versioned manifest filename.
python3 preview.py
```

Commit the updated files and reimport the pack in Nuvio. GitHub raw content may be cached briefly.

## Attribution

Based on the BingeCat Fusion pack. Original artwork and baseline rules belong to their respective creators and trademark owners. This is an independently maintained configuration, not an official BingeCat project. Redistribution licensing has not been verified; no license over third-party artwork is asserted. Contact the repository owner for rights concerns.
