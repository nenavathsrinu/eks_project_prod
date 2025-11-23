# Architecture Diagram PNG Generation Guide

This guide explains multiple ways to generate a PNG image from the Mermaid architecture diagram.

## Method 1: HTML File (Easiest - No Installation Required)

1. **Open the HTML file:**
   - Double-click `generate-diagram.html` or open it in any web browser

2. **Save as PNG:**
   - Right-click on the rendered diagram
   - Select "Save image as..." or "Copy image"
   - Save as `architecture-diagram.png`

**Pros:** No installation needed, works on any system  
**Cons:** Manual save step required

---

## Method 2: Mermaid CLI (Recommended for Automation)

### Installation

**Windows (PowerShell):**
```powershell
npm install -g @mermaid-js/mermaid-cli
```

**macOS/Linux:**
```bash
npm install -g @mermaid-js/mermaid-cli
```

### Usage

**Windows:**
```powershell
node generate-diagram.js
```

**macOS/Linux:**
```bash
chmod +x generate-diagram.sh
./generate-diagram.sh
```

**Or directly:**
```bash
mmdc -i architecture-diagram.md -o architecture-diagram.png -w 2400 -H 1800 -b white
```

**Pros:** Automated, high quality, scriptable  
**Cons:** Requires Node.js and npm

---

## Method 3: Python Script

### Installation

**Option A - Using mermaid.ink API:**
```bash
pip install requests pillow
```

**Option B - Using Playwright:**
```bash
pip install playwright
playwright install chromium
```

### Usage

```bash
python generate-diagram.py
```

The script will try different methods automatically:
1. mermaid-cli (if installed)
2. Playwright (if installed)
3. mermaid.ink API (if requests installed)

**Pros:** Cross-platform, multiple fallback options  
**Cons:** Requires Python and dependencies

---

## Method 4: Online Tool (No Installation)

1. **Visit:** https://mermaid.live/

2. **Copy the Mermaid code:**
   - Open `architecture-diagram.md`
   - Copy the content between ````mermaid` and ```` ``` blocks

3. **Paste into mermaid.live:**
   - Paste the code in the editor
   - Click "Download PNG" or "Download SVG"

**Pros:** No installation, works anywhere  
**Cons:** Requires internet, manual copy/paste

---

## Method 5: VS Code Extension

1. **Install Mermaid Preview extension:**
   - Open VS Code
   - Go to Extensions
   - Search for "Markdown Preview Mermaid Support"
   - Install it

2. **Preview and Export:**
   - Open `architecture-diagram.md` in VS Code
   - Use preview (Ctrl+Shift+V / Cmd+Shift+V)
   - Right-click diagram → Save as Image

**Pros:** Integrated with editor  
**Cons:** Requires VS Code

---

## Method 6: Docker (If You Have Docker)

```bash
docker run --rm -v "$PWD:/data" minlag/mermaid-cli \
  -i /data/architecture-diagram.md \
  -o /data/architecture-diagram.png \
  -w 2400 -H 1800 -b white
```

**Pros:** No local installation needed  
**Cons:** Requires Docker

---

## Recommended Approach

### For Quick One-Time Use:
**Use Method 1 (HTML file)** - Just open `generate-diagram.html` in browser and save

### For Automation/Scripting:
**Use Method 2 (Mermaid CLI)** - Install once, use in scripts

### For Cross-Platform:
**Use Method 3 (Python script)** - Works on Windows, macOS, Linux

---

## Troubleshooting

### "mmdc command not found"
- Install mermaid-cli: `npm install -g @mermaid-js/mermaid-cli`
- Ensure Node.js is installed: `node --version`

### "Python script fails"
- Install dependencies: `pip install requests playwright`
- For Playwright: `playwright install chromium`

### "HTML doesn't render"
- Check browser console for errors
- Ensure internet connection (for Mermaid CDN)
- Try a different browser

### "Image quality is low"
- Increase dimensions: `-w 3200 -H 2400`
- Use SVG format instead: `-o architecture-diagram.svg`

---

## Output File

All methods will generate: **`architecture-diagram.png`**

**Recommended dimensions:** 2400x1800 pixels  
**Format:** PNG (or SVG for vector graphics)

---

## Quick Start (Fastest Method)

1. Open `generate-diagram.html` in your browser
2. Right-click the diagram
3. Save as PNG

That's it! 🎉



