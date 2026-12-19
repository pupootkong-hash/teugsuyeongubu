import json, re, urllib.request

PLOTS = {
    "education": "https://zeta-ai.io/ko/plots/857e3a82-565c-4501-8ddc-fad3eef9b57f/profile?share_id=10fholue",
    "response": "https://zeta-ai.io/ko/plots/06d997fe-c6fe-4174-bc8b-5297111fac2a/profile?share_id=02tu5vcgk",
    "management": "https://zeta-ai.io/ko/plots/30d25660-d9a5-461b-8ce6-1f7188566ee8/profile?share_id=s6vm7m2aoq",
}

def og(html, prop):
    m = re.search(r'property="og:%s" content="([^"]*)"' % prop, html)
    return m.group(1) if m else None

out = {}
for key, url in PLOTS.items():
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    image, desc = og(html, "image"), og(html, "description")
    if image and "image.zeta-ai.io" in image:
        out[key] = {"image": image, "description": desc or ""}

if len(out) == len(PLOTS):
    with open("covers.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("updated", list(out))
else:
    print("skip: incomplete", list(out))
