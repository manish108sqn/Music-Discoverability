import json
from pathlib import Path

# ---------- Configuration ----------
INPUT_FILE = "final_summary.json"
PRETTY_JSON_FILE = "final_summary_pretty.json"
HTML_REPORT_FILE = "final_summary_report.html"

# ---------- Read input ----------
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    raw = json.load(f)

# ---------- Extract embedded JSON ----------
text = raw[0]["content"]["parts"][0]["text"]
data = json.loads(text)

# ---------- Save pretty JSON ----------
with open(PRETTY_JSON_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print(f"✅ Pretty JSON saved to {PRETTY_JSON_FILE}")

# ---------- Generate HTML ----------
html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Research Report</title>

<style>
body {{
    font-family: Arial, Helvetica, sans-serif;
    margin: 40px;
    background: #f4f6f8;
    color: #333;
}}

.container {{
    max-width: 1200px;
    margin: auto;
}}

.card {{
    background: white;
    border-radius: 10px;
    padding: 25px;
    margin-bottom: 25px;
    box-shadow: 0 2px 8px rgba(0,0,0,.1);
}}

h1 {{
    color: #1DB954;
}}

h2 {{
    border-bottom: 2px solid #1DB954;
    padding-bottom: 8px;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
}}

th {{
    background: #1DB954;
    color: white;
    padding: 10px;
}}

td {{
    border: 1px solid #ddd;
    padding: 10px;
}}

ul {{
    line-height: 1.8;
}}

.question {{
    margin-top: 25px;
    padding: 15px;
    background: #fafafa;
    border-left: 5px solid #1DB954;
}}

.confidence {{
    color: green;
    font-weight: bold;
}}

.summary {{
    color:#666;
}}

</style>
</head>

<body>

<div class="container">

<h1>Research Report</h1>

<div class="card">
<h2>Top Product Opportunities</h2>
<ul>
"""

for item in data.get("top_product_opportunities", []):
    html += f"<li>{item}</li>"

html += "</ul></div>"

# Research Answers
html += """
<div class="card">
<h2>Research Answers</h2>
"""

for answer in data.get("research_answers", []):
    html += f"""
<div class="question">
<h3>{answer['question']}</h3>

<p>{answer['answer']}</p>

<p class="summary">
<b>Evidence:</b><br>
{answer['evidence_summary']}
</p>

<p class="confidence">
Confidence: {answer['confidence']}
</p>

</div>
"""

html += "</div>"

# Root Causes
html += """
<div class="card">
<h2>Root Causes</h2>

<table>
<tr>
<th>Problem</th>
<th>Reason</th>
<th>Severity</th>
<th>Confidence</th>
</tr>
"""

for rc in data.get("root_causes", []):
    html += f"""
<tr>
<td>{rc['problem']}</td>
<td>{rc['reason']}</td>
<td>{rc['severity']}</td>
<td>{rc['confidence']}</td>
</tr>
"""

html += "</table></div>"

# Target Segment
segment = data.get("target_segment", {})

html += f"""
<div class="card">
<h2>Target Segment</h2>

<p><strong>{segment.get("segment","")}</strong></p>

<p>{segment.get("why_this_segment","")}</p>

<h3>Pain Points</h3>

<ul>
"""

for p in segment.get("pain_points", []):
    html += f"<li>{p}</li>"

html += "</ul></div>"

# Business Case
business = data.get("business_case", {})

html += f"""
<div class="card">
<h2>Business Case</h2>

<p>{business.get("why_it_matters","")}</p>

<h3>Business Impact</h3>

<p>{business.get("business_impact","")}</p>

<h3>Expected Outcomes</h3>

<ul>
"""

for outcome in business.get("expected_outcomes", []):
    html += f"<li>{outcome}</li>"

html += "</ul></div>"

# MVP
mvp = data.get("recommended_mvp", {})

html += f"""
<div class="card">

<h2>Recommended MVP</h2>

<h3>{mvp.get("name","")}</h3>

<p>{mvp.get("summary","")}</p>

<h3>Core Problem</h3>

<p>{mvp.get("core_problem","")}</p>

<h3>Why AI?</h3>

<p>{mvp.get("why_ai_is_needed","")}</p>

<h3>User Experience</h3>

<p>{mvp.get("user_experience","")}</p>

<h3>Success Metrics</h3>

<ul>
"""

for metric in mvp.get("success_metrics", []):
    html += f"<li>{metric}</li>"

html += """
</ul>

</div>

</div>

</body>
</html>
"""

# ---------- Save HTML ----------
with open(HTML_REPORT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

print(f"✅ HTML report saved to {HTML_REPORT_FILE}")
