import socket

def check_subdomain(base_domain, subdomain):
    fqdn = f"{subdomain}.{base_domain}"
    try:
        ip = socket.gethostbyname(fqdn)
        return fqdn, ip
    except Exception:
        return None

def enum_from_wordlist(base_domain, wordlist_path, max_results=20):
    results = []
    with open(wordlist_path, 'r', encoding='utf-8') as f:
        for line in f:
            sub = line.strip()
            if not sub:
                continue
            r = check_subdomain(base_domain, sub)
            if r:
                results.append(r)
                if len(results) >= max_results:
                    break
    return results
