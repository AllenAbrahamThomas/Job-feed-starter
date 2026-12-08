# NOTES

- **What broke:** Fresher detection selected the wrong number in ranges such as `0-2 yrs` and `1-3 years`, excluding eligible jobs.
- City normalization was case-sensitive, causing inconsistent city names.
- Duplicate detection failed when titles/cities differed in case or URLs contained tracking parameters.
- **What changed:** Updated experience parsing to use the lowest number in a range.
- Added case-insensitive city normalization and alias handling.
- Improved deduplication using normalized URLs and removal of tracking parameters.
- Added job search, city filtering, role search, and newest-first sorting through the HTTP API.
- Built a responsive frontend and added GitHub Pages deployment.
- **What was thrown away:** Case-sensitive comparisons, last-number experience parsing, and duplicate detection based only on raw company/title/city values.
