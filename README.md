# Personal Website

A simple static personal site, ready to host on **GitHub Pages**.

---

## Deploy to GitHub Pages

### 1. Create a GitHub repository

- Go to [github.com/new](https://github.com/new).
- **Repository name:**
  - **Option A (recommended for a main personal site):**  
    Use `YOUR_USERNAME.github.io` (e.g. `kashmot2.github.io`)  
    → Your site will be at **https://YOUR_USERNAME.github.io**
  - **Option B:**  
    Use any name (e.g. `personal-website`)  
    → Your site will be at **https://YOUR_USERNAME.github.io/personal-website**
- Set visibility to **Public**. Do **not** add a README, .gitignore, or license (this folder already has content).

### 2. Push this folder to the repo

In a terminal, from this `personal-website` folder:

```bash
cd /home/alex/personal-website

git init
git add .
git commit -m "Initial commit: personal site"
git branch -M main
git remote add origin https://github.com/kashmot2/kashmot2.github.io.git
git push -u origin main
```

### 3. Turn on GitHub Pages

- Open your repo on GitHub → **Settings** → **Pages** (in the left sidebar).
- Under **Source**, choose **GitHub Actions** (the workflow builds the main site and the 3D world at `/world/`).
- Click **Save**.

After each push to `main`, the workflow builds and deploys. The site is at **https://kashmot2.github.io**; the 3D world is at **https://kashmot2.github.io/world/**.

---

## 3D World (Explore)

A WebGL/Three.js 3D scene lives in `world/`. It’s inspired by messenger-style spherical worlds.

**Run locally (requires Node/npm):**

```bash
cd world
npm install
npm run dev
```

Then open **http://localhost:5173**. From the main site, use the **Explore** nav link (points to `world/`).

**Agent workflow:** See `AGENT.md` for Cursor Agent context and `WORKFLOW_PROMPTS.md` for phase-by-phase prompts. Use `./tools/build.sh` and `./tools/dev.sh` from the repo root.

---

## Blender MCP (prompt → Blender objects)

This repo includes a Cursor MCP config snippet at `tools/cursor-mcp-blender.json` and a launcher at `tools/blender-mcp.sh`.

Setup guide: `context/blender_mcp_setup.md`.

### Quick install (project-local MCP config)

- PowerShell (Windows):
  - Run `tools/install-blender-mcp-config.ps1` to copy `tools/cursor-mcp-blender.json` → `.cursor/mcp.json`
- Bash (WSL/Linux/macOS):
  - Run `tools/install-blender-mcp-config.sh` to copy `tools/cursor-mcp-blender.json` → `.cursor/mcp.json`

Then restart Cursor so it reloads MCP servers.

**Production:** The `Deploy to GitHub Pages` workflow (`.github/workflows/deploy-pages.yml`) builds the world app with `--base /world/` and deploys it with the main site. No manual build needed.

---

## Customize

- **Content:** Edit `index.html` (about, projects, contact, links).
- **Styling:** Edit `styles.css` (colors, fonts, layout).  
  - Main colors are in the `:root` variables at the top.

---

## Custom domain (optional)

To use a domain like `alex.example.com`:

1. Add a file named `CNAME` in this folder (same level as `index.html`) with one line: your domain, e.g. `alex.example.com`.
2. In your DNS provider, add a CNAME record: `alex` → `YOUR_USERNAME.github.io`.
3. In the repo **Settings → Pages**, you can optionally turn on **Enforce HTTPS** after DNS has propagated.

---

## Local preview

Open `index.html` in a browser, or use a simple server:

```bash
cd /home/alex/personal-website
python3 -m http.server 8000
```

Then visit **http://localhost:8000**.
