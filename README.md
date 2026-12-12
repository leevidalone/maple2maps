# MS2 Map Tracker

A single-page tracker for golden treasure chests across MapleStory 2's exploration maps. Pick a map, click a chest to mark it found, and see per-map and overall progress.

- Progress is saved in your browser (localStorage) only, so clearing site data or switching browser starts fresh
- Progress is saved in your browser (localStorage); use the **Backup** box (Export / Import) to back it up or move it
- Deep links work: `index.html#RoyalRoadPlaza`
- No build step, no dependencies — open `index.html`, or serve the folder (e.g. `python3 -m http.server`)
