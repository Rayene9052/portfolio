"""Import CTF writeups from my GitHub repos into the blog.

For each entry in WRITEUPS it downloads the Markdown, drops the duplicate title, saves every image locally under
public/images/writeups/<slug>/, points links to other repo files (solvers, source) at GitHub, and writes
src/content/writeups/<slug>.md with the front matter below. Safe to re-run: files are overwritten.

Entries with `local` are read from a checkout on disk instead (for private repos). Those entries also set
`private=True`, so the posts don't link to a repo readers can't open.

    python scripts/import_writeups.py            # import everything
    python scripts/import_writeups.py casino     # import only the given slugs
"""

import os
import re
import sys
import urllib.parse
import urllib.request

USER = "Rayene9052"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "src", "content", "writeups")
IMAGES = os.path.join(ROOT, "public", "images", "writeups")

INFERNO = dict(repo="INFERNO_CTF_V2_Web_Writeups", ctf="INFERNO CTF v2", date="2026-09-05", category="Web")
PIONEERS = dict(repo="Pioneers25CTF-Web-Writeups", ctf="Pioneers25 CTF", date="2026-03-24", category="Web")
DARKEST = dict(repo="darkest-hour-ctf-writeups", ctf="Darkest Hour CTF", date="2025-02-16")
# Private repo owned by 3lf3rR: clone it next to the blog first (only Web/ needs to be checked out on Windows).
MANGEKYO = dict(repo="Mangekyo-Local-CTF", owner="3lf3rR", private=True,
                local=os.path.join(os.path.dirname(ROOT), "Mangekyo-Local-CTF"),
                ctf="Mangekyo Local CTF", date="2026-02-10", category="Web")

WRITEUPS = [
    # ---- INFERNO CTF v2 ----
    dict(INFERNO, slug="inferno-casino", path="Casino/README.md", difficulty="Easy-Medium",
         title="Casino: from $100 to $1,000,000 with a WebSocket race",
         description="Everyone starts with $100 and the flag costs $1,000,000. An IDOR in referrals, a WebSocket race condition, a magic number and a JWT close the gap.",
         tags=["idor", "race-condition", "websocket", "jwt"]),
    dict(INFERNO, slug="inferno-catalog", path="Catalog/README.md", difficulty="Medium-Hard",
         title="Catalog: GraphQL suggestions → blind SQLi → SSRF",
         description="Three phases through a single GraphQL endpoint: schema discovery through field suggestions, blind SQL injection, then SSRF through the admin webhook.",
         tags=["graphql", "blind-sqli", "ssrf"]),
    dict(INFERNO, slug="inferno-quarantined", path="Quarantined/README.md", difficulty="Easy",
         title="Quarantined: double extensions vs an async scanner",
         description="A 'ThreatShield Pro' file store that scans uploads asynchronously, beaten by a double extension and a TOCTOU window.",
         tags=["file-upload", "toctou", "race-condition"]),
    dict(INFERNO, slug="inferno-quarantined-revenge", path="Quarantined_REVENGE/README.md", difficulty="Medium",
         title="Quarantined REVENGE: a pure TOCTOU race",
         description="The patched sequel: no filename leak and no extension trick. Just a TOCTOU race in the asynchronous threat pipeline.",
         tags=["toctou", "race-condition", "file-upload"]),
    dict(INFERNO, slug="inferno-recipe", path="Recipe/README.md", difficulty="Easy",
         title="Recipe: LaTeX injection with a double-caret bypass",
         description="A recipe-card PDF generator feeds one field straight into pdflatex. A keyword denylist blocks input, but TeX's ^^ hex notation rebuilds the command at compile time.",
         tags=["latex-injection", "filter-bypass", "pdflatex"]),
    # ---- Pioneers25 CTF (challenges I authored) ----
    dict(PIONEERS, slug="pioneers25-true-warrior", path="Web_Challenges/True_Warrior/README.md", difficulty="Hard",
         title="True Warrior: blind regex NoSQL injection",
         description="An Express + MongoDB admin search passes user input straight into the query. Blind regex enumeration extracts the secret one character at a time.",
         tags=["challenge-author", "nosqli", "mongodb", "blind"]),
    dict(PIONEERS, slug="pioneers25-ciphernote", path="Web_Challenges/CipherNote/README.md", difficulty="Medium-Hard",
         title="CipherNote: Jinja2 SSTI past a WAF blacklist",
         description="A 'zero-knowledge' note app whose live preview feeds render_template_string(). Getting template injection through the WAF blacklist.",
         tags=["challenge-author", "ssti", "jinja2", "waf-bypass"]),
    dict(PIONEERS, slug="pioneers25-nexacorp", path="Web_Challenges/nexacorps/graphql-challenge/README.md", difficulty="Medium-Hard",
         title="NexaCorp: GraphQL introspection bypass to SQLi",
         description="Four-step chain on a GraphQL portal: endpoint discovery, an introspection bypass through a dev header, mass assignment to admin, then SQL injection past a WAF.",
         tags=["challenge-author", "graphql", "mass-assignment", "sqli"]),
    dict(PIONEERS, slug="pioneers25-tabi3a", path="Web_Challenges/Tabi3a_Jemila/README.md", difficulty="Medium-Hard",
         title="Tabi3a: HTTP parameter pollution into the Forbidden Garden",
         description="An Express flower API guards 'The Forbidden Garden' with a middleware. A subtle configuration issue turns HTTP parameter pollution into an authorization bypass.",
         tags=["challenge-author", "hpp", "express", "authz-bypass"]),
    dict(PIONEERS, slug="pioneers25-securemessenger", path="Web_Challenges/SecureMessenger/README.md", difficulty="Hard",
         title="SecureMessenger: RazorLight SSTI through .NET reflection",
         description="Template previews rendered server-side with RazorLight in ASP.NET Core. The keyword filters fall to .NET reflection.",
         tags=["challenge-author", "ssti", "dotnet", "razor"]),
    dict(PIONEERS, slug="pioneers25-alwen-jemila", path="Web_Challenges/Alwen_Jemila/README.md", difficulty="Hard",
         title="Alwen Jemila: CSS injection that leaks the admin's token",
         description="ChromaLeak's multi-pass CSS sanitizer misses non-hex escapes, and attribute selectors exfiltrate the admin's CSRF token, which holds the flag.",
         tags=["challenge-author", "css-injection", "xs-leak", "admin-bot"]),
    dict(PIONEERS, slug="pioneers25-snippetvault", path="Web_Challenges/SnippetVault/README.md", difficulty="Hard",
         title="SnippetVault: a five-stage chain to RCE",
         description="Blind boolean SQLi, a WAF-bypass admin login, a PIN unlock, then command injection: five chained bugs in a Flask snippet platform.",
         tags=["challenge-author", "sqli", "command-injection", "rce"]),
    # ---- Darkest Hour CTF ----
    dict(DARKEST, slug="darkest-hour-bounds", path="Crypto/Bounds/Bounds.md", category="Crypto", difficulty="Easy-Medium",
         title="Bounds: small-exponent RSA with a known prefix",
         description="RSA with e = 17, a 16-byte flag and a partially known prefix. Setting the right bounds recovers the plaintext.",
         tags=["rsa", "small-exponent"]),
    dict(DARKEST, slug="darkest-hour-cookie", path="Crypto/Cookie/Cookie.md", category="Crypto", difficulty="Medium",
         title="Cookie: the crypto is in the session",
         description="A plain register and login page, where the real challenge is the session cookie.",
         tags=["cookies", "encoding", "cyberchef"]),
    dict(DARKEST, slug="darkest-hour-guesser", path="Crypto/Guesser/Guesser.md", category="Crypto", difficulty="Medium",
         title="Guesser: six letters, seven tries, mod 29",
         description="Guess a secret six-letter word from scores computed modulo 29. Modular inversion recovers it instead of brute force.",
         tags=["modular-arithmetic", "netcat", "python"]),
    dict(DARKEST, slug="darkest-hour-sketchy", path="Forensics/Sketchy/README.md", category="Forensics", difficulty="Medium",
         title="Sketchy: a drawn password in a memory dump",
         description="Someone draws their passwords. Volatility pulls the drawing out of a Windows memory dump and GIMP makes it readable.",
         tags=["memory-forensics", "volatility", "gimp"]),
    dict(DARKEST, slug="darkest-hour-gdbjail-1", path="Misc/GDBjail1/GDBjail1.md", category="Misc", difficulty="Easy",
         title="GDBjail 1: escaping a debugger jail",
         description="A GDB session behind a blacklist that only blocks the python commands.",
         tags=["jail", "gdb"]),
    dict(DARKEST, slug="darkest-hour-gdbjail-2", path="Misc/GDBjail2/GDBjail2.md", category="Misc", difficulty="Medium",
         title="GDBjail 2: only set, x, continue, help and quit",
         description="The whitelist sequel: escape GDB with just five allowed commands.",
         tags=["jail", "gdb"]),
    dict(DARKEST, slug="darkest-hour-love-match", path="Misc/Love Match/README.md", category="Misc", difficulty="Easy-Medium",
         title="Love Match: two points inside a heart",
         description="The server only says 'True Love!' when both coordinates fall inside a heart-shaped mathematical region.",
         tags=["math", "netcat"]),
    dict(DARKEST, slug="darkest-hour-pixels-samples", path="Misc/Pixels&Samples/README.md", category="Misc", difficulty="Medium",
         title="Pixels & Samples: an image hidden in audio",
         description="A homemade SSTV-style image-to-audio conversion hides a picture in a WAV file. Rebuilding it from the samples.",
         tags=["steganography", "audio", "sox"]),
    dict(DARKEST, slug="darkest-hour-wifi-cracking", path="Misc/Wifi cracking/wifi cracking.md", category="Misc", difficulty="Easy",
         title="Wifi cracking: the 'love' network",
         description="Crack the password of a real Wi-Fi network at the venue, with a USB adapter and a Linux VM.",
         tags=["wifi", "wpa", "wifite"]),
    dict(DARKEST, slug="darkest-hour-catstruction", path="Web/Catsruction/Catstruction.md", category="Web", difficulty="Easy",
         title="Catstruction: the flag is at /flag",
         description="The usual recon comes up empty, so the solve starts from the page source.",
         tags=["web", "source-review"]),
    dict(DARKEST, slug="darkest-hour-gaslighter", path="Web/Gaslighter/Gaslighter.md", category="Web", difficulty="Easy",
         title="Gaslighter: talking an AI out of its flag",
         description="An AI chatbot challenge with source code: reading it shows exactly which word the prompt needs.",
         tags=["ai", "prompt-injection", "source-review"]),
    dict(DARKEST, slug="darkest-hour-gaslighter-2", path="Web/Gaslighter2/Gaslighter2.md", category="Web", difficulty="Easy-Medium",
         title="Gaslighter 2: prompt injection without source",
         description="The harder, no-source sequel: prompting the chatbot until it says what it shouldn't.",
         tags=["ai", "prompt-injection"]),
    dict(DARKEST, slug="darkest-hour-love-portal", path="Web/Love Portal/love portal.md", category="Web", difficulty="Easy-Medium",
         title="Love Portal: LFI with base64 reads",
         description="Local file inclusion across the portal's pages, decoding base64 reads to dig through the source.",
         tags=["lfi", "php", "base64"]),
    dict(DARKEST, slug="darkest-hour-lost-lover", category="OSINT", difficulty="Easy-Medium",
         parts=[f"Osint/Lost Lover {i}.md" for i in range(7)],
         title="Lost Lover: a seven-part OSINT hunt",
         description="Tracking a stolen ruby necklace across a letter, social media, the Wayback Machine, CCTV and car plates, leaked data and what3words.",
         tags=["osint", "wayback-machine", "social-media", "what3words"]),
    # ---- Mangekyo Local CTF (web challenges I authored) ----
    dict(MANGEKYO, slug="mangekyo-marhbe-bik", path="Web/marhbe_bik/README.md", difficulty="Easy",
         title="marhbe_bik: the welcome challenge",
         description="A key-gated welcome page. The page source points to the JavaScript, and the JavaScript gives away the key.",
         tags=["challenge-author", "source-review", "javascript"]),
    dict(MANGEKYO, slug="mangekyo-sqli1", path="Web/sqli1/README.md", difficulty="Easy",
         title="sqli1: logging in as the real admin",
         description="' OR 1=1-- gets you in, but not as admin. Commenting out the password check for the admin user does.",
         tags=["challenge-author", "sqli", "auth-bypass"]),
    dict(MANGEKYO, slug="mangekyo-docushare", path="Web/DocuShare/README.md", difficulty="Easy",
         title="DocuShare: robots.txt and an IDOR",
         description="robots.txt leaks two usernames, and per-user pages with no access control hand over the other user's notes.",
         tags=["challenge-author", "idor", "recon"]),
    dict(MANGEKYO, slug="mangekyo-sqli2", path="Web/sqli2/README.md", difficulty="Easy-Medium",
         title="sqli2: UNION-based extraction from a user search",
         description="A user search that feeds input straight into SQL. UNION SELECT and sqlite_master reveal the table holding the flag.",
         tags=["challenge-author", "sqli", "union", "sqlite"]),
    dict(MANGEKYO, slug="mangekyo-php", path="Web/PHP/README.md", difficulty="Easy-Medium",
         title="PHP: strcmp type juggling",
         description="A login that blocks 'admin' with === but trusts strcmp() == 0. Sending user[] as an array slips through.",
         tags=["challenge-author", "php", "type-juggling", "auth-bypass"]),
    dict(MANGEKYO, slug="mangekyo-based-corps", path="Web/Based_Corps/README.md", difficulty="Medium",
         title="Based Corps: command injection in hex",
         description="A corporate contact form that only runs commands once they are hex-encoded. Encode, inject, read the flag.",
         tags=["challenge-author", "command-injection", "encoding"]),
    dict(MANGEKYO, slug="mangekyo-biscuits", path="Web/Biscuits/README.md", difficulty="Medium",
         title="Biscuits: forging an XOR-encrypted session cookie",
         description="The session cookie is base64 over a repeating-key XOR. A known-plaintext guess recovers the key, and a forged admin cookie opens /admin.",
         tags=["challenge-author", "cookies", "xor", "crypto"]),
    dict(MANGEKYO, slug="mangekyo-blue-waves", path="Web/Blue_Wave/README.md", difficulty="Medium",
         title="Blue Waves: Jinja2 SSTI in a search preview",
         description="The blog's search preview renders your query with render_template_string(). {{7*7}} turns into 49, and then into a shell.",
         tags=["challenge-author", "ssti", "jinja2", "rce"]),
    dict(MANGEKYO, slug="mangekyo-jwt", path="Web/JWT/README.md", difficulty="Medium",
         title="JWT: cracking a weak secret to become admin",
         description="A guest JWT signed with HS256 and a guessable secret. John the Ripper with rockyou cracks it, and a re-signed admin token opens the files.",
         tags=["challenge-author", "jwt", "weak-secret", "john"]),
    dict(MANGEKYO, slug="mangekyo-intra", path="Web/intra/README.md", difficulty="Medium",
         title="Intra: SSRF past a loopback blacklist",
         description="An internal link-preview service blocks every spelling of localhost except one: 127.0.0.1 written as the decimal 2130706433.",
         tags=["challenge-author", "ssrf", "filter-bypass"]),
]

GITHUB_BLOB = re.compile(r"https://github\.com/([^/]+)/([^/]+)/(?:blob|raw)/([^/]+)/(.+)")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "blog-importer"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def quote_path(path):
    return "/".join(urllib.parse.quote(p) for p in path.split("/"))


def raw_url(repo, path, owner=USER):
    return f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{quote_path(path)}"


def read(w, path):
    """Bytes of a repo file: from the local checkout when the entry has one, otherwise from GitHub."""
    if w.get("local"):
        with open(os.path.join(w["local"], path), "rb") as f:
            return f.read()
    return fetch(raw_url(w["repo"], path, w.get("owner", USER)))


def resolve(w, md_dir, target):
    """Return (source, repo_path) for a link inside a writeup, or (None, None) for external links.

    `source` is a raw URL for images in other repos of mine, or None when the file is read with read()."""
    target = target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    target = urllib.parse.unquote(re.sub(r'\s+"[^"]*"$', "", target))  # drop an optional "title"
    m = GITHUB_BLOB.match(target)
    if m and m.group(1) == USER:
        return f"https://raw.githubusercontent.com/{USER}/{m.group(2)}/{m.group(3)}/{quote_path(m.group(4))}", m.group(4)
    if re.match(r"^[a-z]+://|^#|^mailto:", target):
        return None, None
    # A leading slash means the repo root, as GitHub renders it.
    base = "" if target.startswith("/") else md_dir
    path = os.path.normpath(os.path.join(base, target.lstrip("/"))).replace("\\", "/")
    return "", path


def safe_name(name):
    base, ext = os.path.splitext(os.path.basename(name))
    base = re.sub(r"[^A-Za-z0-9_-]+", "-", base).strip("-").lower() or "image"
    return base + ext.lower()


def localize(md, w, md_dir, slug):
    out_dir = os.path.join(IMAGES, slug)
    seen = {}

    def image(m):
        alt, target = m.group(1), m.group(2)
        src, path = resolve(w, md_dir, target)
        if src is None:
            return m.group(0)
        key = src or path
        name = seen.get(key)
        if not name:
            name = safe_name(path)
            while name in seen.values():
                name = "x-" + name
            try:
                data = fetch(src) if src else read(w, path)
            except Exception as e:  # a private repo has no public URL to fall back to, so drop the image
                print(f"  ! image {target}: {e}")
                return "" if w.get("private") else f"![{alt}]({src or raw_url(w['repo'], path)})"
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name), "wb") as f:
                f.write(data)
            seen[key] = name
        return f"![{alt}](/images/writeups/{slug}/{name})"

    def link(m):
        text, target = m.group(1), m.group(2)
        src, path = resolve(w, md_dir, target)
        if src is None:
            return m.group(0)
        if w.get("private"):
            return text  # readers can't open the private repo, so keep just the text
        return f"[{text}](https://github.com/{w.get('owner', USER)}/{w['repo']}/blob/HEAD/{quote_path(path)})"

    # Image targets may contain spaces, so match up to the closing parenthesis.
    md = re.sub(r"!\[([^\]]*)\]\(([^)\n]+)\)", image, md)
    md = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\n]+)\)", link, md)
    return md


def clean(md):
    lines = md.replace("\r\n", "\n").split("\n")
    # Drop the first heading (the title, shown by the page header instead).
    for i, line in enumerate(lines[:6]):
        if line.lstrip().startswith("#"):
            del lines[i]
            break
    # The page title is the only h1, and "## 1 — Recon" becomes "## Recon". Lines inside ``` fences
    # are code (shell or robots.txt comments), so leave them alone.
    in_code = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        elif not in_code:
            line = re.sub(r"^# ", "## ", line)
            lines[i] = re.sub(r"^(#{2,4}) \d+ — ", r"\1 ", line)
    md = "\n".join(lines).strip()
    md = re.sub(r"^(\*\*[A-Za-z ]+:\*\*.*?)\s*$", r"\1  ", md, flags=re.M)  # keep meta lines on separate lines
    # "## Category\nWeb" and "## Difficulty\nMedium" sections repeat what the page header already shows.
    md = re.sub(r"^## (Category|Difficulty)\n+[^\n#]+\n+(---\n+)?", "", md, flags=re.M)
    return md.strip()


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build(w):
    repo = w["repo"]
    if "parts" in w:
        chunks = []
        for p in w["parts"]:
            body = read(w, p).decode("utf-8")
            body = localize(clean(body), w, os.path.dirname(p), w["slug"])
            body = re.sub(r"^## ", "### ", body, flags=re.M)
            chunks.append(f"## {os.path.splitext(os.path.basename(p))[0]}\n\n{body}")
        body = "\n\n---\n\n".join(chunks)
        source_path = os.path.dirname(w["parts"][0])
    else:
        body = read(w, w["path"]).decode("utf-8")
        body = localize(clean(body), w, os.path.dirname(w["path"]), w["slug"])
        source_path = os.path.dirname(w["path"])

    fm = [
        "---",
        f"title: {yaml_str(w['title'])}",
        f"description: {yaml_str(w['description'])}",
        f"date: {w['date']}",
        f"ctf: {w['ctf']}",
        f"category: {w['category']}",
    ]
    if w.get("difficulty"):
        fm.append(f"difficulty: {w['difficulty']}")
    fm.append(f"tags: [{', '.join(w['tags'])}]")
    if not w.get("private"):
        fm.append(f"source: https://github.com/{w.get('owner', USER)}/{repo}/tree/HEAD/{quote_path(source_path)}")
    fm += [
        "---",
        "",
        "<!-- Imported from GitHub by scripts/import_writeups.py. Edit the repo and re-run, or edit here. -->",
        "",
    ]
    with open(os.path.join(CONTENT, w["slug"] + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(fm) + body + "\n")


def main():
    only = set(sys.argv[1:])
    for w in WRITEUPS:
        if only and w["slug"] not in only:
            continue
        print(f"- {w['slug']}")
        build(w)


if __name__ == "__main__":
    main()
