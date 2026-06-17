from urllib.parse import urlparse
import tldextract

_SPECIAL_EXCL = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                    "0123456789.-_~:/?#[]@$&'()*+,;=%")

# Possible urls
# https://github.com
# http://abc.com
# barinderpreet.com
# 123.32.1.321/something
# oracle.com
# orac!e.com
# oracle.com
def extract_feature(url):
    try:
        parsed_url = urlparse(url if "://" in url else "http://" + url)
    except Exception:
        parsed_url = urlparse("")
    
    hostname = parsed_url.hostname or ""

    scheme = parsed_url.scheme or ""

    hostname_len  = len(hostname)
    url_len  = len(url)
    path_len = len(parsed_url.path)
    query_len = len(parsed_url.query)

    hostname_letters   = sum(c.isalpha() for c in hostname)
    url_letters   = sum(c.isalpha() for c in url)

    hostname_digits    = sum(c.isdigit() for c in hostname)
    url_digits    = sum(c.isdigit() for c in url)

    hostname_specials  = sum(c not in _SPECIAL_EXCL for c in hostname)
    url_specials  = sum(c not in _SPECIAL_EXCL for c in url)

    parsed_tld = tldextract.extract(url)

    subdomain_len = len(parsed_tld.subdomain)
    domain_len = len(parsed_tld.domain)
    suffix_len = len(parsed_tld.suffix)

    return {
        "URLLength": url_len,
        "HostnameLength": hostname_len,
        "PathLength": path_len,
        "QueryLength": query_len,
        "HostnameLetters": hostname_letters,
        "URLLetters": url_letters,
        "HostnameDigits": hostname_digits,
        "URLDigits": url_digits,
        "HostnameSpecials": hostname_specials,
        "URLSpecials": url_specials,
        "SubdomainLength": subdomain_len,
        "DomainLength": domain_len,
        "SuffixLength": suffix_len
    }
