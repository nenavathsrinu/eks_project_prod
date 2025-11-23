/**
 * Node.js script to generate PNG from Mermaid diagram
 * 
 * Prerequisites:
 * npm install -g @mermaid-js/mermaid-cli
 * 
 * Usage:
 * node generate-diagram.js
 */

const fs = require('fs');
const { execSync } = require('child_process');

// Read the Mermaid diagram from architecture-diagram.md
const markdownContent = fs.readFileSync('architecture-diagram.md', 'utf8');

// Extract the Mermaid diagram code
const mermaidMatch = markdownContent.match(/```mermaid\n([\s\S]*?)\n```/);
if (!mermaidMatch) {
    console.error('Could not find Mermaid diagram in architecture-diagram.md');
    process.exit(1);
}

const mermaidDiagram = mermaidMatch[1];

// Create a temporary .mmd file
const tempFile = 'architecture-diagram-temp.mmd';
fs.writeFileSync(tempFile, mermaidDiagram);

console.log('Generating PNG from Mermaid diagram...');
console.log('Using mermaid-cli (mmdc)...\n');

try {
    // Use mermaid-cli to generate PNG
    execSync(`mmdc -i ${tempFile} -o architecture-diagram.png -w 2400 -H 1800 -b white`, {
        stdio: 'inherit'
    });
    
    console.log('\n✅ Success! PNG generated: architecture-diagram.png');
    
    // Clean up temp file
    fs.unlinkSync(tempFile);
    
} catch (error) {
    console.error('\n❌ Error generating PNG:', error.message);
    console.log('\nAlternative options:');
    console.log('1. Install mermaid-cli: npm install -g @mermaid-js/mermaid-cli');
    console.log('2. Use the HTML file: Open generate-diagram.html in browser and save as PNG');
    console.log('3. Use online tool: https://mermaid.live/');
    
    // Clean up temp file
    if (fs.existsSync(tempFile)) {
        fs.unlinkSync(tempFile);
    }
    
    process.exit(1);
}



