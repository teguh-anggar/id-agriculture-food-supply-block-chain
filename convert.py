#!/usr/bin/env python3
"""Convert markdown to HTML with Mermaid diagram support."""

import markdown
import re
from pathlib import Path

# Read markdown file
md_file = Path("blockchain_agriculture_framework.md")
md_content = md_file.read_text(encoding="utf-8")

# Process mermaid blocks - convert them to div elements for Mermaid.js
def convert_mermaid_blocks(content):
    """Convert ```mermaid blocks to <pre class="mermaid"> for rendering."""
    pattern = r'```mermaid\n(.*?)```'
    def replace_mermaid(match):
        mermaid_code = match.group(1)
        return f'<pre class="mermaid">\n{mermaid_code}</pre>'
    return re.sub(pattern, replace_mermaid, content, flags=re.DOTALL)

# Process the content
md_processed = convert_mermaid_blocks(md_content)

# Convert to HTML with extensions
html_body = markdown.markdown(
    md_processed,
    extensions=['tables', 'fenced_code', 'toc']
)

# Create styled HTML document with Mermaid.js
html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blockchain-Enabled Agriculture Food Supply Chain Framework for Indonesia</title>
    
    <!-- Mermaid.js for diagram rendering -->
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({{ 
            startOnLoad: true,
            theme: 'default',
            securityLevel: 'loose',
            flowchart: {{
                useMaxWidth: true,
                htmlLabels: true,
                curve: 'basis'
            }}
        }});
    </script>
    
    <style>
        :root {{
            --primary: #2d5a27;
            --secondary: #4ecdc4;
            --accent: #45b7d1;
            --bg: #f8faf8;
            --text: #1a1a2e;
            --border: #e0e0e0;
        }}
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.8;
            color: var(--text);
            background: var(--bg);
            max-width: 900px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        
        h1 {{
            color: var(--primary);
            font-size: 2.2em;
            border-bottom: 4px solid var(--secondary);
            padding-bottom: 15px;
            margin: 30px 0 20px;
        }}
        
        h2 {{
            color: var(--primary);
            font-size: 1.6em;
            margin: 35px 0 15px;
            padding-bottom: 8px;
            border-bottom: 2px solid var(--border);
        }}
        
        h3 {{
            color: var(--accent);
            font-size: 1.3em;
            margin: 25px 0 12px;
        }}
        
        h4 {{
            color: #555;
            font-size: 1.1em;
            margin: 20px 0 10px;
        }}
        
        p {{
            margin: 12px 0;
            text-align: justify;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            background: white;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            border-radius: 8px;
            overflow: hidden;
        }}
        
        th {{
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            padding: 14px 12px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 12px;
            border-bottom: 1px solid var(--border);
        }}
        
        tr:hover {{
            background: #f5f5f5;
        }}
        
        code {{
            background: #e8f4f8;
            padding: 3px 8px;
            border-radius: 4px;
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 0.9em;
            color: #c7254e;
        }}
        
        pre {{
            background: #1e1e1e;
            color: #d4d4d4;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 20px 0;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }}
        
        pre code {{
            background: transparent;
            color: inherit;
            padding: 0;
        }}
        
        /* Mermaid diagram styling */
        pre.mermaid {{
            background: white;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 16px rgba(0,0,0,0.1);
            border: 1px solid var(--border);
            text-align: center;
        }}
        
        .mermaid {{
            display: flex;
            justify-content: center;
            margin: 25px 0;
        }}
        
        .mermaid svg {{
            max-width: 100%;
            height: auto;
        }}
        
        blockquote {{
            border-left: 4px solid var(--secondary);
            padding: 15px 20px;
            margin: 20px 0;
            background: #e8f8f7;
            border-radius: 0 8px 8px 0;
        }}
        
        /* GitHub-style alerts */
        blockquote:has(strong:first-child) {{
            padding: 15px 20px;
        }}
        
        ul, ol {{
            margin: 15px 0;
            padding-left: 30px;
        }}
        
        li {{
            margin: 8px 0;
        }}
        
        hr {{
            border: none;
            height: 2px;
            background: linear-gradient(90deg, var(--primary), var(--secondary), var(--accent));
            margin: 40px 0;
            border-radius: 2px;
        }}
        
        strong {{
            color: var(--primary);
        }}
        
        .header-banner {{
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 50%, var(--accent) 100%);
            color: white;
            padding: 40px;
            border-radius: 12px;
            margin-bottom: 30px;
            text-align: center;
        }}
        
        .header-banner h1 {{
            color: white;
            border: none;
            margin: 0;
            font-size: 1.8em;
        }}
        
        .footer {{
            margin-top: 50px;
            padding: 20px;
            background: var(--primary);
            color: white;
            text-align: center;
            border-radius: 8px;
        }}
        
        /* Alert boxes styling */
        .alert {{
            padding: 16px 20px;
            margin: 20px 0;
            border-radius: 8px;
            border-left: 4px solid;
        }}
        
        .alert-note {{
            background: #e7f3ff;
            border-color: #0969da;
        }}
        
        .alert-tip {{
            background: #e6ffec;
            border-color: #1a7f37;
        }}
        
        .alert-important {{
            background: #fff8e6;
            border-color: #9a6700;
        }}
        
        .alert-warning {{
            background: #fff5e6;
            border-color: #bc4c00;
        }}
        
        .alert-caution {{
            background: #ffebe9;
            border-color: #cf222e;
        }}
        
        @media print {{
            body {{
                max-width: 100%;
                padding: 20px;
            }}
            
            table {{
                page-break-inside: avoid;
            }}
            
            h2, h3 {{
                page-break-after: avoid;
            }}
            
            pre.mermaid {{
                page-break-inside: avoid;
            }}
        }}
    </style>
</head>
<body>
    <div class="header-banner">
        <h1>🌾 Blockchain-Enabled Agriculture Food Supply Chain Framework for Indonesia</h1>
        <p style="margin-top: 15px; opacity: 0.9;">Comprehensive Solution for Food Sovereignty and Economic Welfare</p>
    </div>
    
    {html_body}
    
    <div class="footer">
        <p>Framework Version 1.0 | January 2026</p>
        <p>National Agricultural Digitalization Task Force</p>
    </div>
</body>
</html>'''

# Write HTML file
html_file = Path("blockchain_agriculture_framework.html")
html_file.write_text(html_template, encoding="utf-8")
print(f"✅ Created: {html_file}")

# Create PDF-ready HTML
pdf_html = html_template.replace(
    '<title>',
    '<title>PDF - '
).replace(
    'max-width: 900px;',
    'max-width: 100%;'
)

pdf_file = Path("blockchain_agriculture_framework_print.html")
pdf_file.write_text(pdf_html, encoding="utf-8")
print(f"✅ Created: {pdf_file}")

print("\n📁 All files created successfully with Mermaid diagram support!")
print("   - blockchain_agriculture_framework.md (Markdown)")
print("   - blockchain_agriculture_framework.html (HTML with diagrams)")  
print("   - blockchain_agriculture_framework_print.html (Print to PDF)")
print("\n💡 Note: Diagrams require internet connection to load Mermaid.js library")
