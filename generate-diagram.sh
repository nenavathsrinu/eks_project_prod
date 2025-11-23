#!/bin/bash

# Script to generate PNG from Mermaid diagram
# Prerequisites: npm install -g @mermaid-js/mermaid-cli

echo "Generating PNG from Mermaid diagram..."
echo ""

# Check if mmdc is installed
if ! command -v mmdc &> /dev/null; then
    echo "❌ mermaid-cli (mmdc) is not installed"
    echo ""
    echo "Install it with:"
    echo "  npm install -g @mermaid-js/mermaid-cli"
    echo ""
    echo "Alternative options:"
    echo "1. Open generate-diagram.html in browser and save as PNG"
    echo "2. Use online tool: https://mermaid.live/"
    exit 1
fi

# Extract Mermaid diagram from markdown
if [ ! -f "architecture-diagram.md" ]; then
    echo "❌ architecture-diagram.md not found"
    exit 1
fi

# Create temporary .mmd file
TEMP_FILE="architecture-diagram-temp.mmd"

# Extract mermaid code block
sed -n '/```mermaid/,/```/p' architecture-diagram.md | sed '1d;$d' > "$TEMP_FILE"

# Generate PNG
echo "Generating architecture-diagram.png..."
mmdc -i "$TEMP_FILE" -o architecture-diagram.png -w 2400 -H 1800 -b white

if [ $? -eq 0 ]; then
    echo "✅ Success! PNG generated: architecture-diagram.png"
    rm "$TEMP_FILE"
else
    echo "❌ Error generating PNG"
    rm "$TEMP_FILE"
    exit 1
fi



