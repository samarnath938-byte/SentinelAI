
from urllib.parse import urlparse
import re
import ipaddress


def extract_features(url):

    parsed = urlparse(
        url if "://" in url else "http://" + url
    )

    hostname = parsed.hostname or ""
    domain_parts = hostname.split(".")

    tld = domain_parts[-1] if len(domain_parts) > 1 else ""

    try:
        ipaddress.ip_address(hostname)
        is_ip = 1
    except ValueError:
        is_ip = 0

    letters = sum(c.isalpha() for c in url)

    obfuscated = len(
        re.findall(r"%[0-9a-fA-F]{2}", url)
    )

    special_chars = sum(
        not c.isalnum() for c in url
    )

    total_length = max(len(url), 1)

    return {
        "URLLength": len(url),
        "DomainLength": len(hostname),
        "IsDomainIP": is_ip,
        "TLDLength": len(tld),
        "NoOfSubDomain": max(0, len(domain_parts) - 2),
        "NoOfObfuscatedChar": obfuscated,
        "ObfuscationRatio": obfuscated / total_length,
        "NoOfLettersInURL": letters,
        "LetterRatioInURL": letters / total_length,
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),
        "NoOfOtherSpecialCharsInURL": sum(
            url.count(c) for c in ["@", "!", "$", ",", ";", " "]
        ),
        "SpacialCharRatioInURL": special_chars / total_length,
        "IsHTTPS": 1 if parsed.scheme.lower() == "https" else 0
    }
