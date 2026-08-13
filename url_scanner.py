import re
from urllib.parse import urlparse


def scan_url(url):

    reasons = []
    score = 0

    parsed = urlparse(url)

    # Check HTTPS
    if parsed.scheme != "https":
        score += 2
        reasons.append("URL does not use HTTPS")

    # Check IP address
    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", parsed.hostname or ""):
        score += 3
        reasons.append("URL uses an IP address")

    # Check @ symbol
    if "@" in url:
        score += 3
        reasons.append("URL contains @ symbol")

    # Check URL length
    if len(url) > 100:
        score += 2
        reasons.append("URL is unusually long")

    # Suspicious keywords
    suspicious_words = [
        "login",
        "verify",
        "verification",
        "password",
        "account",
        "update",
        "secure",
        "confirm",
        "bank"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 1
            reasons.append(f"Contains suspicious keyword: {word}")
            break

    # URL shorteners
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "goo.gl",
        "is.gd"
    ]

    if any(domain in url.lower() for domain in shorteners):
        score += 3
        reasons.append("Uses a URL shortening service")

    # Final result
    if score >= 5:
        risk = "High"
    elif score >= 3:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "url": url,
        "risk": risk,
        "score": score,
        "reasons": reasons
    }

if __name__ == "__main__":

    test_url = "http://192.168.1.20/login/verify"

    result = scan_url(test_url)

    print(result)