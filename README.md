# CyberAttacks.au / CyberAttacks.nz

Public tracker of cyber attacks and data breaches in Australia and New Zealand since 1 November 2026, built and maintained by Pavel Chmelar.

- Live: https://cyberattacks.au (this repo) and https://cyberattacks.nz (repo bboydewil/nz-cyber-tracker).
- `index.html` holds the whole page; incident data is in `<script id="data" type="application/json">`. Each incident has `cc` (["AU"], ["NZ"] or both).
- `tools/build_nz.py index.html <nz-repo>/index.html` makes the New Zealand copy (same page and data, NZ head and social preview).
- Data is refreshed by a scheduled Claude task.
