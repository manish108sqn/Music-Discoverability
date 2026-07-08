import json
from pathlib import Path
from html import escape

INPUT_FILE = "final_summary.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    raw = json.load(f)

# Extract Gemini JSON string
text = raw[0]["content"]["parts"][0]["text"]
data = json.loads(text)

# Pretty JSON
pretty_json = "spotify_product_strategy.json"

with open(pretty_json, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"✓ Wrote {pretty_json}")


def render(obj):
    """Recursively render JSON into HTML."""
    if isinstance(obj, dict):
        html = "<table>"
        for k, v in obj.items():
            html += f"""
            <tr>
                <th>{escape(str(k))}</th>
                <td>{render(v)}</td>
            </tr>
            """
        html += "</table>"
        return html

    elif isinstance(obj, list):
        html = "<ul>"
        for item in obj:
            html += f"<li>{render(item)}</li>"
        html += "</ul>"
        return html

    else:
        return escape(str(obj))


html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">

<title>Spotify Product Strategy Report</title>

<style>

body {{
    font-family: Arial, Helvetica, sans-serif;
    margin:40px;
    background:#fafafa;
}}

h1 {{
    color:#1DB954;
}}

table {{
    width:100%;
    border-collapse:collapse;
    margin-bottom:25px;
}}

th {{
    width:280px;
    background:#1DB954;
    color:white;
    text-align:left;
    padding:10px;
    vertical-align:top;
}}

td {{
    border:1px solid #ddd;
    padding:10px;
}}

ul {{
    margin:0;
}}

li {{
    margin-bottom:8px;
}}

.section {{
    background:white;
    border-radius:8px;
    padding:20px;
    margin-bottom:25px;
    box-shadow:0 0 8px rgba(0,0,0,.08);
}}

</style>

</head>

<body>

<h1>Spotify AI Product Strategy Report</h1>

"""

for section, value in data.items():

    html += f"""
    <div class="section">
        <h2>{escape(section.replace("_"," ").title())}</h2>
        {render(value)}
    </div>
    """

html += """
</body>
</html>
"""

report = "spotify_product_strategy.html"

Path(report).write_text(html, encoding="utf-8")

print(f"✓ Wrote {report}")
