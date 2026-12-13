import json, os, re, urllib.request

USER = "Auperior"
PER_ROW = 2  # 1 kar do to ek line me ek repo dikhega

req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=updated",
    headers={
        "Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN', '')}",
        "Accept": "application/vnd.github+json",
    },
)
repos = json.load(urllib.request.urlopen(req))
repos = [r for r in repos if not r["fork"] and r["name"].lower() != USER.lower()]

def card(name):
    img = (
        "https://github-readme-stats.vercel.app/api/pin/"
        f"?username={USER}&repo={name}&theme=tokyonight"
        "&bg_color=0D1117&title_color=00F7FF&icon_color=00F7FF"
        "&text_color=FFFFFF&border_color=00F7FF&hide_border=false"
    )
    return (
        f'<td align="center"><a href="https://github.com/{USER}/{name}">'
        f'<img src="{img}" alt="{name}"/></a></td>'
    )

rows = []
for i in range(0, len(repos), PER_ROW):
    cells = "".join(card(r["name"]) for r in repos[i:i + PER_ROW])
    rows.append(f"<tr>{cells}</tr>")

block = '<table align="center">\n' + "\n".join(rows) + "\n</table>" if rows else "<p align='center'>Coming soon...</p>"

with open("README.md", encoding="utf-8") as f:
    text = f.read()

text = re.sub(
    r"<!--REPOS:START-->.*?<!--REPOS:END-->",
    f"<!--REPOS:START-->\n{block}\n<!--REPOS:END-->",
    text,
    flags=re.S,
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)
