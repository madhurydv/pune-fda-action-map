# Pune FDA action map

**Live site:** https://pune-fda-action-map.vercel.app

An illustrated map and searchable list of news reports about Maharashtra FDA action on food businesses in Pune district.

It is a record of what was reported at the time. It is not a rating or a warning, and current licence status has not been checked. Independent project, not affiliated with the Maharashtra FDA or FSSAI.

## Corrections

If an entry is wrong or out of date, email madydvmail@gmail.com or [open an issue](https://github.com/madhurydv/pune-fda-action-map/issues/new?title=Correction). On evidence, such as a restoration letter, an FDA or court order or a corrected news report, the entry will be corrected, marked with the update or removed.

## Rules for the data

- Open the report before adding an entry. Copy the name, area and action as the report gives them.
- Give a reason only if the report ties it to that outlet.
- Every entry needs an outlet, a date and a link.

## Update the data

1. Add a line to `src/places.txt`:
   `name|area|detail|type|action|reason|source key`
   - type: `E` eatery, `B` bakery or sweets, `G` grocery app, `O` caterer or supplier
   - action: `S` licence suspended, `R` registration suspended, `C` registration cancelled, `N` ordered to stop
   - To annotate an entry, add one more field: `|Licence restored on 5 January 2027, per the owner's FDA letter`
2. Add the report to `src/sources.txt` if it is new: `key|outlet|YYYY-MM-DD|url`
3. For a new area, add its coordinates to `A` in `build.py`. If it is outside the city, also give it an island position in `ISLANDS`. If it is at the edge of the city, run `python3 make_land.py` (needs `shapely`).
4. Run `python3 build.py`, which checks the data and writes `index.html`. Building needs Python 3 only, no packages.

## Sources

Each entry links to its news report. Leads came from India Food Network's [Food Safety Watch](https://foodsafety.indiafoodnetwork.in/).

Ward outlines are from [DataMeet](https://github.com/datameet/Municipal_Spatial_Data), licensed [CC BY-SA 2.5 India](https://creativecommons.org/licenses/by-sa/2.5/in/), and simplified. The illustrations are original; the format is inspired by The Pudding's [Happy map](https://pudding.cool/2026/02/happy-map/).
