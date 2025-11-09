import argparse, os
from . import port_scanner, banner_grabber, subdomain_enum, vuln_checker, report

def default_ports():
    # common ports for quick scan
    return [21,22,23,25,53,80,110,139,143,443,445,3389,8080]

def main():
    p = argparse.ArgumentParser(description='ReconX - starter recon toolkit (lab only)')
    p.add_argument('-d','--domain', required=True, help='target domain (base domain)')
    p.add_argument('-w','--wordlist', default='data/wordlist.txt', help='subdomain wordlist path')
    p.add_argument('-o','--out', default='recon_report.html', help='output HTML report')
    args = p.parse_args()

    target = args.domain
    print(f"[*] ReconX starting for {target}")

    # subdomain enumeration
    subs = []
    if os.path.exists(args.wordlist):
        print("[*] Running subdomain enumeration...")
        subs = subdomain_enum.enum_from_wordlist(target, args.wordlist, max_results=20)
        for s,ip in subs:
            print(f"[+] Found subdomain: {s} -> {ip}")
    else:
        print("[!] Wordlist not found, skipping subdomain enum")


    # port scanning
    ports = default_ports()
    print(f"[*] Scanning {len(ports)} ports on {target}...")
    scans = port_scanner.scan_ports(target, ports)
    for port, is_open, banner in scans:
        if is_open:
            print(f"[+] Port {port} open - banner: {banner[:120]}")


    # vuln matching
    db = vuln_checker.load_vuln_db()
    all_vulns = []
    for port, is_open, banner in scans:
        if is_open:
            findings = vuln_checker.match_banners_to_vulns(banner, db)
            if findings:
                all_vulns.extend(findings)
                for f in findings:
                    print(f"[!] Potential vuln: {f.get('product')} - {f.get('cve')}")


    rep = {
        'target': target,
        'subdomains': subs,
        'ports': scans,
        'vulns': all_vulns
    }
    out = report.render_html(rep, args.out)
    print(f"[*] Report written to {out}")


if __name__ == '__main__':
    main()
