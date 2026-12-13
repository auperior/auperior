import json, os, re, urllib.request, html

USER = "Auperior"
PER_ROW = 2

req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=updated",
    headers={
        "Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN', '')}",
        "Accept": "application/vnd.github+json",
    },
)
repos = json.load(urllib.request.urlopen(req))
repos = [r for r in repos if not r["fork"] and not r["private"]
         and r["name"].lower() != USER.lower()]
print(f"Found {len(repos)} public repos")

def card(r):
    name = html.escape(r["name"])
    desc = html.escape(r["description"] or "No description yet")
    lang = html.escape(r["language"] or "—")
    return (
        f'<td width="50%" valign="top">'
        f'<h3><a href="{r["html_url"]}">📁 {name}</a></h3>'
        f'<p>{desc}</p>'
        f'<sub>🟦 {lang} &nbsp;|&nbsp; ⭐ {r["stargazers_count"]} &nbsp;|&nbsp; 🍴 {r["forks_count"]}</sub>'
        f'</td>'
    )

rows = []
for i in range(0, len(repos), PER_ROW):
    chunk = repos[i:i + PER_ROW]
    cells = "".join(card(r) for r in chunk)
    if len(chunk) < PER_ROW:
        cells += "<td></td>" * (PER_ROW - len(chunk))
    rows.append(f"<tr>{cells}</tr>")

block = ('<table align="center">\n' + "\n".join(rows) + "\n</table>") if rows \
        else '<p align="center">Coming soon...</p>'

with open("README.md", encoding="utf-8") as f:
    text = f.read()

text = re.sub(
    r"<!--REPOS:START-->.*?<!--REPOS:END-->",
    lambda m: f"<!--REPOS:START-->\n{block}\n<!--REPOS:END-->",
    text,
    flags=re.S,
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)
