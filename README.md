# kashmot2.github.io

Personal portfolio and 3D explorable world.

![Three.js](https://img.shields.io/badge/Three.js-black?logo=three.js)
![HTML](https://img.shields.io/badge/HTML-E34F26?logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS-1572B6?logo=css3&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222?logo=github&logoColor=white)

## Visit

| Page | URL |
|------|-----|
| Portfolio | **[kashmot2.github.io](https://kashmot2.github.io)** |
| 3D World | **[kashmot2.github.io/world](https://kashmot2.github.io/world/)** |

## What Is This

- **Main site** — portfolio landing page with projects, about, and contact info
- **3D World** — a WebGL/Three.js scene you can walk around in, inspired by messenger-style spherical worlds

## Tech Stack

| Tool | Purpose |
|------|---------|
| HTML / CSS | Main portfolio layout |
| Three.js | 3D world rendering |
| Vite | Dev server & build for the 3D world |
| GitHub Actions | Auto-deploy on push to `main` |

## Run Locally

**Portfolio:**
```bash
python3 -m http.server 8000
# open http://localhost:8000
```

**3D World:**
```bash
cd world
npm install
npm run dev
# open http://localhost:5173
```

## Structure

```
index.html       — Portfolio homepage
styles.css       — Global styles
world/           — Three.js 3D explorable scene
.github/         — CI/CD deploy workflow
```

## License

MIT

