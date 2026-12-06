# Profile README package notes

## Upload contents

Upload `README.md` and the entire `assets/` directory to the root of the public repository `arpitsingh6055/arpitsingh6055` (the same repository name as the GitHub username).

Keep the folder name `assets` and preserve all file paths. GitHub resolves the image references in `README.md` relative to the repository root.

## Local asset policy

All embedded visual assets in this package are stored locally in `assets/`:

- `hero-banner.svg` — original static gradient hero banner
- `intro-loop.gif` — locally generated animated typewriter line
- `badges/*.svg` — original local social and project badges
- `three-pillars.svg` — original three-pillar graphic
- `technology-toolkit.svg` — original typographic technology board; does not embed a third-party icon pack
- `github-native-activity.svg` — explanatory graphic; contains no synthetic contribution numbers
- `footer-wave.svg` — original closing visual
- small project status/test badges — original local SVGs

The README contains no remote image embeds, remote fonts, JavaScript, CSS CDN, badge-service URLs, typing-SVG URLs, stats-card URLs, or skill-icon URLs. Outbound links are retained only where a visitor can open an external profile, product, store listing, or repository.

## Visual asset provenance

The SVG and GIF assets in this package were authored locally for this README. They are not copied from a third-party image CDN. No third-party image or badge renderer is needed at runtime. The SVGs use simple shapes and text and include no scripts or external references.

## Freshness and accuracy notes

- Referral Scout capability details and test count are based on its public repository README at the time this package was prepared.
- SheCare's 86 unit/widget tests and MVP / not-yet-released status are based on its public repository README at the time this package was prepared.
- The GitHub activity section intentionally avoids snapshot metrics; the native contribution graph belongs to GitHub's profile UI.
- Public links remain dependent on their respective services, as expected for navigation. This does not affect the README's embedded images or layout.
