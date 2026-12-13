import json, os, urllib.request

def fetch():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return [[0] * 7 for _ in range(53)]
    q = 'query{user(login:"siddharth-meka-16"){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount}}}}}}'
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "bearer " + token})
    data = json.load(urllib.request.urlopen(req))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [[d["contributionCount"] for d in w["contributionDays"]] for w in weeks]

colors = ["#1b1d3a", "#5b4b9e", "#a78bfa", "#ff7ad9", "#7df9ff"]
cells = ""
for x, week in enumerate(fetch()):
    for y, n in enumerate(week):
        level = 0 if n == 0 else 1 if n < 3 else 2 if n < 6 else 3 if n < 10 else 4
        glow = f' class="w" style="animation-delay:{(x + y) * 0.07:.2f}s"' if level else ""
        cells += f'<rect x="{36 + x * 15.7:.1f}" y="{26 + y * 15.7:.1f}" width="12" height="12" rx="3" fill="{colors[level]}"{glow}/>'

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 160" width="900" role="img" aria-label="GitHub contributions">'
       '<style>.w{animation:w 3s ease-in-out infinite}@keyframes w{50%{opacity:.35}}</style>'
       '<rect x="3" y="3" width="894" height="154" rx="24" fill="#0c0d20" stroke="#a78bfa" stroke-width="3"/>'
       + cells + "</svg>")
open("assets/heatmap.svg", "w").write(svg)
