#!/usr/bin/env python3
"""Offline checks for a suspicious link or IBAN. Makes no network requests.

Usage:
  python3 check.py link "https://example.com/path"
  python3 check.py iban "GB82 WEST 1234 5698 7654 32"

Prints JSON. "none_found" never means safe.
"""
import ipaddress
import json
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

# Brand -> its own registrable domains. Not exhaustive: a miss is not evidence.
BRANDS = {
    "royalmail": ["royalmail.com"], "evri": ["evri.com"],
    "dpd": ["dpd.co.uk", "dpd.com", "dpd.ro"], "dhl": ["dhl.com", "dhl.co.uk", "dhl.de"],
    "ups": ["ups.com"], "usps": ["usps.com"], "fedex": ["fedex.com"],
    "hmrc": ["gov.uk"], "dvla": ["gov.uk"], "govuk": ["gov.uk"],
    "paypal": ["paypal.com", "paypal.me", "paypalobjects.com"],
    "amazon": ["amazon.com", "amazon.co.uk", "amazon.de", "amazon.fr", "amazon.it",
               "amazon.es", "amazon.ca", "amazon.com.au", "amazon.ie"],
    "apple": ["apple.com"], "icloud": ["icloud.com", "apple.com"],
    "microsoft": ["microsoft.com", "microsoftonline.com", "microsoftstore.com"],
    "google": ["google.com", "google.co.uk", "google.ro", "googleusercontent.com",
               "googlemail.com", "googleapis.com", "googletagmanager.com",
               "google-analytics.com", "googleadservices.com", "googlesyndication.com",
               "googlevideo.com"],
    "netflix": ["netflix.com"], "facebook": ["facebook.com", "facebookmail.com"],
    "instagram": ["instagram.com", "cdninstagram.com"], "whatsapp": ["whatsapp.com"],
    "telegram": ["telegram.org"], "booking": ["booking.com"],
    "hsbc": ["hsbc.co.uk", "hsbc.com"], "barclays": ["barclays.co.uk", "barclays.com"],
    "lloydsbank": ["lloydsbank.com", "lloydsbank.co.uk"], "natwest": ["natwest.com"],
    "santander": ["santander.co.uk", "santander.com"], "monzo": ["monzo.com"],
    "revolut": ["revolut.com"], "wise": ["wise.com"],
    "coinbase": ["coinbase.com"], "binance": ["binance.com"],
    "fancourier": ["fancourier.ro"], "bancatransilvania": ["bancatransilvania.ro"],
    "bcr": ["bcr.ro"], "brd": ["brd.ro"], "anaf": ["anaf.ro"], "olx": ["olx.ro"],
    "maib": ["maib.md"], "victoriabank": ["victoriabank.md"],
    "roblox": ["roblox.com"], "spotify": ["spotify.com"], "metamask": ["metamask.io"],
    "trustwallet": ["trustwallet.com"], "fiverr": ["fiverr.com"], "ebay": ["ebay.com", "ebay.co.uk"],
    "linkedin": ["linkedin.com"], "docusign": ["docusign.com", "docusign.net"],
    "dropbox": ["dropbox.com", "dropboxusercontent.com", "dropboxstatic.com"], "wetransfer": ["wetransfer.com"],
    "adobe": ["adobe.com"], "outlook": ["outlook.com", "office.com", "live.com"],
    "office365": ["office365.com", "office.com", "microsoft.com"], "steam": ["steampowered.com", "steamcommunity.com"],
    "ledger": ["ledger.com"], "trezor": ["trezor.io"], "uniswap": ["uniswap.org"],
    "opensea": ["opensea.io"], "kraken": ["kraken.com"], "klarna": ["klarna.com"],
    "vinted": ["vinted.com", "vinted.co.uk", "vinted.ro"], "airbnb": ["airbnb.com", "airbnb.co.uk"],
    "wellsfargo": ["wellsfargo.com", "wellsfargomedia.com"], "bankofamerica": ["bankofamerica.com"],
    "americanexpress": ["americanexpress.com"], "citibank": ["citibank.com", "citi.com"],
    "halifax": ["halifax.co.uk"], "tsb": ["tsb.co.uk"], "starlingbank": ["starlingbank.com"],
    "dkb": ["dkb.de"], "sparkasse": ["sparkasse.de"], "swedbank": ["swedbank.com", "swedbank.se"],
    "raiffeisen": ["raiffeisen.ro", "raiffeisen.at", "raiffeisen.ch"], "unicredit": ["unicredit.ro", "unicredit.it"],
    "intesasanpaolo": ["intesasanpaolo.com"], "posteitaliane": ["posteitaliane.it", "poste.it"],
    "caixabank": ["caixabank.es", "caixabank.com"], "bbva": ["bbva.com", "bbva.es"],
    "correos": ["correos.es"], "laposte": ["laposte.fr", "laposte.net"], "colissimo": ["laposte.fr"],
    "swisspass": ["swisspass.ch"], "sameday": ["sameday.ro"], "cargus": ["cargus.ro"],
    "ghiseul": ["ghiseul.ro"], "hidroelectrica": ["hidroelectrica.ro"], "emag": ["emag.ro"],
    "moldindconbank": ["micb.md"],
    "aramex": ["aramex.com"], "parcelforce": ["parcelforce.com"],
}
# Everyday words: only meaningful beside a word such as "login" or "pay".
COMMON_WORDS = {"apple", "wise", "booking", "ups", "amazon", "telegram", "adobe", "steam",
                "ledger", "outlook", "kraken", "halifax", "correos", "sameday", "emag"}
LURES = {"login", "signin", "verify", "verification", "secure", "security", "account",
         "update", "confirm", "pay", "payment", "fee", "refund", "parcel", "delivery",
         "track", "tracking", "support", "wallet", "bonus", "unlock", "billing",
         "redelivery", "id", "auth", "alert", "claim", "reward", "rewards", "appeal",
         "recover", "restore", "reset", "password", "invoice", "gift", "helpdesk"}
# A site name built only from such words says nothing about who owns it.
VAGUE = LURES | {"case", "system", "portal", "customer", "service", "services", "help", "center",
                 "centre", "message", "notice", "online", "user", "my", "official", "team", "desk"}
TWO_PART = {"co.uk", "org.uk", "ac.uk", "me.uk", "ltd.uk", "nhs.uk", "police.uk",
            "web.id", "my.id", "biz.id", "or.id", "com.au", "net.au", "org.au", "co.nz", "co.za", "co.in", "com.br",
            "com.tr", "com.ua", "co.il", "com.mx", "co.jp", "com.sg", "com.cn"}
# Any "com.xx" or "co.xx" style ending is shared by many unrelated owners.
SECOND_LEVEL = {"com", "co", "org", "net", "gov", "edu"}
# Anyone can publish a page under these within minutes, so the owner is the part before.
OPEN_HOSTS = {"pages.dev", "workers.dev", "vercel.app", "netlify.app", "github.io", "gitlab.io",
              "gitbook.io", "blogspot.com", "webflow.io", "framer.app", "wixsite.com",
              "weebly.com", "wordpress.com", "web.app", "firebaseapp.com", "amplify.app",
              "wasmer.app", "craftum.io", "godaddysites.com", "myshopify.com", "glitch.me",
              "replit.app", "onrender.com", "herokuapp.com", "surge.sh", "carrd.co",
              "square.site", "strikingly.com", "tilda.ws", "sslip.io", "nip.io", "cpanel.site",
              "sites.google.com", "edgeone.dev", "edgeone.app",
              "duckdns.org", "systeme.io", "linodeusercontent.com", "azurewebsites.net",
              "blob.core.windows.net", "web.core.windows.net", "s3.amazonaws.com", "r2.dev",
              "ngrok-free.app", "ngrok.io", "trycloudflare.com", "hf.space", "lovable.app",
              "base44.app", "notion.site", "webnode.page", "jimdosite.com", "weeblysite.com",
              "bubbleapps.io", "000webhostapp.com", "firebasestorage.googleapis.com",
              "translate.goog", "zapier.app", "fly.dev", "deno.dev", "typedream.app"}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "cutt.ly",
              "rebrand.ly", "rb.gy", "shorturl.at", "s.id", "t.ly", "tiny.cc", "bl.ink", "goo.su", "u.gy",
              "clck.ru", "vk.cc", "lnkd.in", "buff.ly", "qrco.de", "q-r.to", "tr.ee", "v.gd", "urlz.fr"}
CHEAP_TLDS = {"top", "xyz", "icu", "click", "link", "shop", "online", "site", "live",
              "cfd", "sbs", "vip", "buzz", "rest", "cyou", "monster", "quest", "bond",
              "zip", "mov", "tk", "ml", "ga", "cf", "gq"}
RISKY_FILES = (".apk", ".exe", ".scr", ".msi", ".bat", ".iso", ".js", ".vbs", ".dmg")


def open_host(host):
    return next((h for h in OPEN_HOSTS if host.endswith("." + h) or host == "sites.google.com" == h), None)


def registrable(host):
    parts = host.split(".")
    shared = open_host(host)
    if shared and host != shared:
        return ".".join(parts[-len(shared.split(".")) - 1:])
    if len(parts) >= 3 and (
            ".".join(parts[-2:]) in TWO_PART or (parts[-2] in SECOND_LEVEL and len(parts[-1]) == 2)):
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def is_own(host, domains):
    return any(host == d or host.endswith("." + d) for d in domains)


def distance(a, b):
    """Edit distance, with a swap of neighbouring letters counted as one."""
    rows = [list(range(len(b) + 1))]
    for i, ca in enumerate(a, 1):
        row = [i]
        for j, cb in enumerate(b, 1):
            cost = min(rows[i - 1][j] + 1, row[j - 1] + 1, rows[i - 1][j - 1] + (ca != cb))
            if i > 1 and j > 1 and ca == b[j - 2] and a[i - 2] == cb:
                cost = min(cost, rows[i - 2][j - 2] + 1)
            row.append(cost)
        rows.append(row)
    return rows[-1][-1]


def unmask(text):
    """Undo common look-alike swaps."""
    text = text.translate(str.maketrans("013457", "oleast"))
    return text.replace("rn", "m").replace("vv", "w")


def check_link(raw):
    signals = []

    def add(level, code, text):
        signals.append({"level": level, "code": code, "explanation": text})

    url = raw.strip().strip("<>\"'")
    # People often defang links before sharing them.
    url = re.sub(r"^hxxp", "http", url, flags=re.I).replace("[.]", ".").replace("(.)", ".")
    if not re.match(r"^[a-z][a-z0-9+.\-]*://", url, re.I):
        url = "https://" + url
    try:
        parts = urlsplit(url)
        host = (parts.hostname or "").rstrip(".").lower()
        port = parts.port
    except ValueError:
        return {"error": "This could not be read as a web address."}
    if not host:
        return {"error": "This could not be read as a web address."}

    if "@" in parts.netloc:
        add("high", "hidden_host", f"Text before '@' is decoration. The real site is {host}.")

    try:
        ipaddress.ip_address(host)
        add("high", "ip_address", "The link goes to a bare number, not a named site.")
        return finish(raw, host, host, signals)
    except ValueError:
        pass
    if "." not in host:
        return {"error": "This could not be read as a web address."}

    shown = host
    if "xn--" in host:
        try:
            shown = host.encode("ascii").decode("idna")
        except UnicodeError:
            pass
    if any(ord(c) > 127 for c in shown):
        scripts = {unicodedata.name(c, "?").split()[0] for c in shown if c.isalpha()}
        if len(scripts) > 1:
            add("high", "mixed_alphabets", "The address mixes alphabets, a way to imitate a known name.")
        else:
            add("medium", "non_latin_address", "The address uses non-English letters. Check that this is expected.")

    domain = registrable(host)
    labels = host.split(".")
    name = domain.split(".")[0]
    tokens = {t for label in labels[:-1] for t in label.split("-") if t}

    if domain in SHORTENERS:
        add("medium", "shortened", "A shortened link hides the real destination.")
    elif (domain not in {"t.me", "wa.me", "g.co"} and re.fullmatch(r"[a-z0-9]{1,3}\.[a-z]{2}", domain) and re.fullmatch(r"/[A-Za-z0-9]{4,9}", parts.path)
          and re.search(r"[0-9A-Z]", parts.path) and re.search(r"[a-z]", parts.path)):
        add("medium", "shortened", "This looks like a shortened link, which hides the real destination.")

    shared = open_host(host)
    if shared:
        add("medium", "open_hosting", f"Anyone can publish a page on {shared} within minutes. "
            "Do not enter passwords, codes or card details there.")

    for brand, own in BRANDS.items():
        if is_own(host, own):
            continue
        hit = brand in tokens or (len(brand) >= 6 and brand not in COMMON_WORDS
                                  and any(brand in label.replace("revolution", "") for label in labels[:-1]))
        if hit:
            if brand in COMMON_WORDS and not (tokens & LURES):
                continue
            # A different ending on the exact name may be a real country site.
            if name == brand and not shared and domain.split(".")[-1] not in CHEAP_TLDS and not (tokens & LURES):
                add("medium", "unlisted_brand_domain",
                    f"Uses the name '{brand}' on {domain}, which is not in this tool's list. Check the official site.")
            else:
                add("high", "brand_on_other_domain",
                    f"Mentions '{brand}', but the real site is {domain}, not {own[0]}.")
            break
        # Swapped characters (arnazon, paypa1) are deliberate even for everyday words.
        if len(brand) >= 5 and any(t != brand and unmask(t) == brand for t in tokens):
            add("high", "lookalike", f"'{domain}' imitates the spelling of {own[0]}.")
            break
        if len(brand) >= 6 and brand not in COMMON_WORDS:
            candidates = {name} | {t for t in tokens if len(t) >= 6}
            if any(unmask(c) == brand or (c[0] == brand[0] and distance(c, brand) == 1) for c in candidates):
                add("high", "lookalike", f"'{domain}' looks like a misspelling of {own[0]}.")
                break

    words = name.split("-")
    if len(words) >= 2 and all(w in VAGUE for w in words):
        add("medium", "vague_name", f"The name {domain} is made only of general words. It does not say who owns the site.")
    if re.search(r"(^|[.-])\d{1,3}[.-]\d{1,3}[.-]\d{1,3}[.-]\d{1,3}([.-]|$)", host):
        add("medium", "machine_address", "The address contains a machine's number, which real companies do not send to customers.")
    elif any(re.search(r"\d{8,}|(?=\w*\d)(?=\w*[a-f])[0-9a-f]{12,}", label) for label in labels[:-1]):
        add("low", "random_name", "Part of the address looks machine-made.")
    if re.search(r"/[a-z_-]*(login|log-in|signin|sign-in|verify|verification)[a-z_-]*\.html?$", parts.path, re.I):
        add("medium", "loose_login_page", "A sign-in page stored as a single file is common on copied or hacked sites.")
    if set(parts.path.lower().strip("/").split("/")) & (set(BRANDS) - COMMON_WORDS) and not any(
            is_own(host, own) for own in BRANDS.values()):
        add("low", "brand_in_path", f"A known name appears after the slash, but the real site is {domain}.")

    if domain.split(".")[-1] in CHEAP_TLDS:
        add("low", "cheap_ending", "This web ending is common in throwaway sites, though honest sites use it too.")
    if parts.scheme.lower() == "http":
        add("low", "no_encryption", "The link is not encrypted. Do not enter details there.")
    elif parts.scheme.lower() != "https":
        add("medium", "unusual_scheme", f"This is a '{parts.scheme}' link, not a normal web page.")
    if port not in (None, 80, 443):
        add("medium", "unusual_port", "The address uses an unusual port.")
    if len(labels) >= 5:
        add("medium", "many_parts", f"A long address can hide the real site, which is {domain}.")
    if domain.count("-") >= 2:
        add("low", "many_hyphens", "Several hyphens in the site name are common in fake sites.")
    if parts.path.lower().endswith(RISKY_FILES):
        add("high", "program_download", "The link downloads a program. Do not open it.")
    if re.search(r"https?://", unquote(parts.query), re.I):
        add("medium", "redirect", "The link carries a second address and may send you elsewhere.")

    return finish(raw, host, domain, signals)


def finish(raw, host, domain, signals):
    levels = [s["level"] for s in signals]
    if "high" in levels:
        risk = "high"
    elif "medium" in levels or levels.count("low") >= 2:
        risk = "medium"
    elif levels:
        risk = "low"
    else:
        risk = "none_found"
    return {"input": raw, "host": host, "real_site": domain, "risk": risk, "signals": signals,
            "note": "Text check only: nothing was opened or looked up. No signals does not mean safe."}


IBAN_LENGTHS = {
    "AD": 24, "AT": 20, "BE": 16, "BG": 22, "CH": 21, "CY": 28, "CZ": 24, "DE": 22,
    "DK": 18, "EE": 20, "ES": 24, "FI": 18, "FR": 27, "GB": 22, "GR": 27, "HR": 21,
    "HU": 28, "IE": 22, "IS": 26, "IT": 27, "LI": 21, "LT": 20, "LU": 20, "LV": 21,
    "MC": 27, "MD": 24, "MT": 31, "NL": 18, "NO": 15, "PL": 28, "PT": 25, "RO": 24,
    "SE": 24, "SI": 19, "SK": 24, "SM": 27, "TR": 26, "UA": 29,
}


def check_iban(raw):
    iban = re.sub(r"[\s\-]", "", raw).upper()
    note = ("Well formed does not mean trustworthy: this cannot show who owns the account. "
            "Confirm new bank details by phone, on a number you already had.")
    # The IBAN itself is not echoed, so it does not end up in logs.
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", iban):
        return {"valid_format": False, "reason": "This is not laid out like an IBAN.", "note": note}
    country = iban[:2]
    expected = IBAN_LENGTHS.get(country)
    result = {"country": country, "note": note}
    if expected and len(iban) != expected:
        return {**result, "valid_format": False,
                "reason": f"{country} IBANs have {expected} characters; this has {len(iban)}."}
    digits = "".join(str(int(c, 36)) for c in iban[4:] + iban[:4])
    if int(digits) % 97 != 1:
        return {**result, "valid_format": False,
                "reason": "The check digits are wrong: a typing mistake or an invented number."}
    return {**result, "valid_format": True}


def main(argv):
    if len(argv) != 3 or argv[1] not in ("link", "iban"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    result = check_link(argv[2]) if argv[1] == "link" else check_iban(argv[2])
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if "error" in result else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
