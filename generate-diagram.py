#!/usr/bin/env python3
"""
Python script to generate PNG from Mermaid diagram using mermaid.ink API
or by using playwright/selenium to render the HTML.

Prerequisites:
    pip install requests pillow
    OR
    pip install playwright
    playwright install chromium

Usage:
    python generate-diagram.py
"""

import os
import sys
import re
import subprocess

def extract_mermaid_from_markdown():
    """Extract Mermaid diagram code from architecture-diagram.md"""
    if not os.path.exists('architecture-diagram.md'):
        print("❌ architecture-diagram.md not found")
        sys.exit(1)
    
    with open('architecture-diagram.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract mermaid code block
    pattern = r'```mermaid\n(.*?)```'
    match = re.search(pattern, content, re.DOTALL)
    
    if not match:
        print("❌ Could not find Mermaid diagram in architecture-diagram.md")
        sys.exit(1)
    
    return match.group(1).strip()

def generate_via_api(mermaid_code):
    """Generate PNG using mermaid.ink API"""
    try:
        import requests
        from base64 import b64encode
        
        # Encode diagram
        encoded = b64encode(mermaid_code.encode()).decode()
        url = f"https://mermaid.ink/img/{encoded}"
        
        print("Generating PNG via mermaid.ink API...")
        response = requests.get(url, timeout=30)
        
        if response.status_code == 200:
            with open('architecture-diagram.png', 'wb') as f:
                f.write(response.content)
            print("✅ Success! PNG generated: architecture-diagram.png")
            return True
        else:
            print(f"❌ API returned status code: {response.status_code}")
            return False
    except ImportError:
        print("⚠️  requests library not installed. Install with: pip install requests")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def generate_via_playwright(mermaid_code):
    """Generate PNG using Playwright to render HTML"""
    try:
        from playwright.sync_api import sync_playwright
        
        html_content = f"""<!DOCTYPE html>
<html>
<head>
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <style>
        body {{ margin: 0; padding: 20px; background: white; }}
        .mermaid {{ background: white; }}
    </style>
</head>
<body>
    <div class="mermaid">
{mermaid_code}
    </div>
    <script>
        mermaid.initialize({{ startOnLoad: true, theme: 'default' }});
    </script>
</body>
</html>"""
        
        with open('temp-diagram.html', 'w') as f:
            f.write(html_content)
        
        print("Generating PNG via Playwright...")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(f"file://{os.path.abspath('temp-diagram.html')}")
            page.wait_for_selector('.mermaid', timeout=10000)
            page.screenshot(path='architecture-diagram.png', full_page=True)
            browser.close()
        
        os.remove('temp-diagram.html')
        print("✅ Success! PNG generated: architecture-diagram.png")
        return True
    except ImportError:
        print("⚠️  playwright not installed. Install with: pip install playwright && playwright install chromium")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def generate_via_mermaid_cli(mermaid_code):
    """Generate PNG using mermaid-cli (mmdc)"""
    temp_file = 'architecture-diagram-temp.mmd'
    
    try:
        with open(temp_file, 'w') as f:
            f.write(mermaid_code)
        
        print("Generating PNG via mermaid-cli (mmdc)...")
        result = subprocess.run(
            ['mmdc', '-i', temp_file, '-o', 'architecture-diagram.png', 
             '-w', '2400', '-H', '1800', '-b', 'white'],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ Success! PNG generated: architecture-diagram.png")
            os.remove(temp_file)
            return True
        else:
            print(f"❌ Error: {result.stderr}")
            if os.path.exists(temp_file):
                os.remove(temp_file)
            return False
    except FileNotFoundError:
        print("⚠️  mermaid-cli (mmdc) not found. Install with: npm install -g @mermaid-js/mermaid-cli")
        return False

def main():
    print("AWS EKS Architecture Diagram - PNG Generator\n")
    
    # Extract Mermaid code
    mermaid_code = extract_mermaid_from_markdown()
    
    # Try different methods in order of preference
    methods = [
        ("mermaid-cli", generate_via_mermaid_cli),
        ("Playwright", generate_via_playwright),
        ("mermaid.ink API", generate_via_api),
    ]
    
    for method_name, method_func in methods:
        print(f"\nTrying {method_name}...")
        if method_func(mermaid_code):
            return
    
    print("\n❌ All methods failed. Please try one of these:")
    print("1. Install mermaid-cli: npm install -g @mermaid-js/mermaid-cli")
    print("2. Install Playwright: pip install playwright && playwright install chromium")
    print("3. Open generate-diagram.html in browser and save as PNG")
    print("4. Use online tool: https://mermaid.live/")

if __name__ == '__main__':
    main()



