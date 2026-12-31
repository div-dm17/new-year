# New Year Studio

An evergreen, zero-backend New Year countdown, global midnight wave tracker, and yearly Time Capsule built as a single `index.html` for GitHub Pages.

## Features
- **Evergreen Auto-Rollover**: Automatically targets `currentYear + 1` every year (or override via `?year=YYYY`).
- **Personalized Shareable Greetings**: Customize greetings via URL parameters:
  - `?to=Name`
  - `?from=YourName`
  - `?msg=Custom+message`
  - `?year=2027`
- **Interactive Celestial Sky & Fireworks**: Twinkling starfield, rising rocket trails, additive-blended bursts, click-anywhere-to-launch fireworks, and optional Web Audio chimes.
- **Preview Midnight & Ambient TV Mode**: Test the midnight celebration anytime or switch to fullscreen TV mode.
- **Global Midnight Wave**: Live local clocks and East-to-West midnight wave progress across 8 cities with zero external APIs.
- **Multi-Year Time Capsule**: Save your Word of the Year and top 3 intentions per year in `localStorage`, switch themes, and export a 1080×1920 (`9:16`) PNG Story Card.

## Host on GitHub Pages
1. Push `index.html` (and this `README.md`) to a GitHub repository.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**, choose `main` and `/ (root)`, and click **Save**.
4. Your site will be live at `https://<your-username>.github.io/<repo-name>/`.
