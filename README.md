# MS2 Map Tracker

A single-page tracker for golden treasure chests across MapleStory 2's exploration maps. Pick a map, click a chest to mark it found, and see per-map and overall progress.

- 222 maps, 915 chests
- Progress is saved in your browser (localStorage); use the **Backup** box (Export / Import) to back it up or move it
- Deep links work: `index.html#RoyalRoadPlaza`
- No build step, no dependencies — open `index.html`, or serve the folder (e.g. `python3 -m http.server`)

## Credit

Chest locations, map images and screenshot/video links come from the Explore guide of
[ArrowVulcan/MS2-Skill-Calculator](https://github.com/ArrowVulcan/MS2-Skill-Calculator) (a MapleStory 2 fansite).
That repository has no licence, so check with its author before making this repo public or redistributing it.
MapleStory 2 and its artwork belong to Nexon.

## Rebuilding the data

`data.js` and the images were generated from a checkout of the original repo:

```
python3 -I build/build.py <path-to-MS2-Skill-Calculator> <output-dir>
```

The script parses the original `map.min.js` as text; it never executes it.
