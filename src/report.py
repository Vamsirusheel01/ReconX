import json, os
from datetime import datetime

HTML_TEMPLATE = """
<html><head><meta charset='utf-8'><title>ReconX Report</title></head><body>
<h1>ReconX Report</h1>
<p>Generated: {generated}</p>
<h2>Target: {target}</h2>
<h3>Subdomains</h3>
<ul>{subdomains}</ul>
<h3>Open Ports & Banners</h3>
<ul>{ports}</ul>
<h3>Vulnerabilities</h3>
<ul>{vulns}</ul>
</body></html>
"""

def render_html(report, out_path):
    sub_html = ''.join(f"<li>{s} - {ip}</li>" for s, ip in report.get('subdomains', []))
    ports_html = ''.join(f"<li>Port {p}: open={open} - {banner}</li>".replace('open=True', 'open').replace('open=False', 'closed') for p, open, banner in report.get('ports', []))
    vulns_list = report.get('vulns', [])
    if vulns_list:
        vulns_html = ''.join(f"<li>{v['product']} ({v.get('version')}) - {v.get('cve')} - {v.get('note','')}</li>" for v in vulns_list)
    else:
        vulns_html = '<li>None found</li>'
    html = HTML_TEMPLATE.format(
        generated=datetime.utcnow().isoformat()+'Z',
        target=report.get('target'),
        subdomains=sub_html,
        ports=ports_html,
        vulns=vulns_html
    )
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    return out_path
