# Nuvio badges — neutral borders

Community-accessible personal configuration based on the currently configured BingeCat-based Fusion pack, with neutral gray (#858283) borders and group colors. Original PNG bytes, shapes, graphic colors, typography, detection rules and ordering are preserved. No BingeCat URLs or account credentials are required at runtime.

- `pack.json`: portable Fusion groups and filters, with repository-relative asset paths.
- `assets/`: original PNGs, copied from the active pack's published asset URLs.
- `assets-manifest.json`: SHA-256 checksums for every image.
- `build.py`: standard-library-only validation and deployment script.

## Direct GitHub import

Import `https://raw.githubusercontent.com/ghanta1996/nuvio-badges/main/badges.json` directly in Nuvio. The JSON references the original PNGs stored in this repository. No local server is required. GitHub availability and internet access are required.

To regenerate after edits: `python3 build.py --base-url https://raw.githubusercontent.com/ghanta1996/nuvio-badges/main && cp dist/badges.json badges.json`. Commit the updated JSON and assets.

## Optional local hosting

Run `python3 build.py --verify`, then `python3 build.py --base-url http://YOUR_LAN_HOST:8092`. Serve only the generated `dist/` directory: `python3 -m http.server 8092 --bind YOUR_LAN_HOST --directory dist`. Import `http://YOUR_LAN_HOST:8092/badges.json` in Nuvio's Fusion badge URL settings. Use the same URL for the separate player badge pack if supported. For a remote deployment, build with your actual HTTPS static-host base URL. A private GitHub raw URL cannot be fetched anonymously by Nuvio; do not embed access tokens.

The LAN host must remain reachable for image loads. Rebuild whenever the host address changes; reimport after changes. No internet connection or BingeCat service is needed by this pack once hosted. Matching is metadata-based: Atmos needs an explicit Atmos or JOC indicator; 5.1/7.1 are independent channel rules. Actual Nuvio group precedence and player rendering must be tested on-device.

## Attribution and distribution

The original badge graphics and baseline rule configuration are from BingeCat and their respective trademark/artwork owners. This is an independently maintained configuration, not an official BingeCat project. No redistribution license was verified. The original artwork and baseline rules retain their respective rights; publication does not imply a license to reuse them. Contact the repository owner with rights concerns. No license is asserted over third-party assets.
