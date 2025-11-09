import json, os

def load_vuln_db(path=None):
    if path is None:
        path = os.path.join(os.path.dirname(__file__), '..', 'data', 'vuln_db.json')
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def match_banners_to_vulns(banner_text, vuln_db):
    findings = []
    if not banner_text:
        return findings
    for vendor, entries in vuln_db.items():
        for entry in entries:
            if entry.get('match') and entry['match'].lower() in banner_text.lower():
                findings.append({
                    'vendor': vendor,
                    'product': entry.get('product'),
                    'version': entry.get('version'),
                    'cve': entry.get('cve'),
                    'note': entry.get('note')
                })
    return findings
