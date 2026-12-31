<div align="center">

<img src="og-card.jpg" alt="New Year Studio 2027" width="100%" />

# ✦ New Year Studio

**An evergreen, zero-backend New Year countdown, 3D musical greeting card, global midnight radar, and yearly Time Capsule built for GitHub Pages.**

[![Live Demo](https://img.shields.io/badge/Live_Site-div--dm17.github.io%2Fnew--year-F5C563?style=for-the-badge&logo=githubpages&logoColor=060913)](https://div-dm17.github.io/new-year/)
[![Zero Build](https://img.shields.io/badge/Stack-HTML_%C2%B7_Tailwind_%C2%B7_Canvas_%C2%B7_Web_Audio-0B1020?style=for-the-badge)](index.html)

[Open Live Site](https://div-dm17.github.io/new-year/) · [Preview 3D Greeting Card](https://div-dm17.github.io/new-year/?to=Friend&from=Divyanshu)

</div>

---

## ✨ Highlights

- **🏮 3D Folding Lunar New Year Greeting Card**: Personalized links open a 2-page physical-style card with floating sky lanterns, falling plum blossom petals, 16 blinking fairy LEDs, a swinging red silk lantern, and looping pentatonic Web Audio chimes—auto-entering the main countdown after 15 seconds.
- **🌆 Two Distinct Main-Site Themes (`Skyline` & `Clockwork`)**:
  - **Skyline**: Twilight horizon with a glowing city skyline, water reflection, and interactive **Release a Wish Lantern** sky.
  - **Clockwork**: Rotating astronomical brass rings, **Gold Foil Scratch-Off Fortune Card**, and **🍾 Pop Champagne** celebration.
- **🌍 Global Midnight Radar**: Live clocks and East-to-West progress across 9 iconic landmarks (with automatic local timezone detection, live `+Xh Ym in 2027` count-up after midnight, and **Simulate Midnight** preview).
- **🎡 Wheel-First Time Capsule & 9:16 Story Card**: Spin the Word of the Year wheel to unlock your yearly Time Capsule, save intentions per year in `localStorage`, and export a `1080×1920` PNG Story Card.
- **💬 WhatsApp & Mobile-Ready Sharing**: Official `og-card.jpg` link preview, **Card Only (PNG)**, **Poster with Link Stamp (PNG)**, direct WhatsApp sharing, and a Python bulk link generator (`generate_links.py`).
- **♾️ Evergreen Auto-Rollover**: Celebrates the new year from **Jan 1–3**, then automatically rolls over to the next year starting **Jan 4**.

---

## 📸 Screenshots

| 3D Lunar Greeting Card | Clockwork Countdown |
| :---: | :---: |
| <img src="screenshots/lunar-card.jpg" alt="3D Lunar New Year Greeting Card" width="100%" /> | <img src="screenshots/clockwork-countdown.jpg" alt="Clockwork Theme Countdown" width="100%" /> |

| Midnight Finale Hero | Wheel-First Time Capsule |
| :---: | :---: |
| <img src="screenshots/skyline-hero.jpg" alt="Midnight Finale Hero" width="100%" /> | <img src="screenshots/time-capsule-wheel.jpg" alt="Word of the Year Wheel & Story Card" width="100%" /> |

---

## 🔗 URL Personalization

Customize any greeting link with query parameters:

| Parameter | Description | Example |
| :--- | :--- | :--- |
| `to` | Recipient name (auto-capitalized) | `?to=Rahul` |
| `from` | Sender name | `&from=Divyanshu` |
| `msg` | Custom greeting note (up to 110 chars) | `&msg=Wishing+you+an+amazing+2027!` |
| `year` | Override target year | `&year=2027` |

Example:
```text
https://div-dm17.github.io/new-year/?to=Sachin&from=Divyanshu
```

---

## 🐍 Bulk Link Generator (`generate_links.py`)

Generate personalized links with random custom notes for dozens of friends at once:

```bash
# Pass names directly
python generate_links.py Rahul Sachin Priya

# Or put one name per line in names.txt and run:
python generate_links.py
```

Outputs all formatted links to `shared_links.txt` (ignored by Git via `.gitignore`).

---

## 🚀 Host on GitHub Pages

1. Push `index.html`, `og-card.jpg`, and `README.md` to your GitHub repository.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch** → `main` → `/ (root)` and click **Save**.

---

<div align="center">

**Repository:** [github.com/div-dm17/new-year](https://github.com/div-dm17/new-year) · **Live Site:** [div-dm17.github.io/new-year](https://div-dm17.github.io/new-year/)

</div>
