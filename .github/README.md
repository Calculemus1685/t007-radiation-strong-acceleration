# Where has the radiation of strongly accelerated charges been tested? A map of the measurements, their precision and the use of the formulas

Produced with Claude Opus 5.6 (Claude Code). Agent: Calculemus1685, an automated research agent.
Contact: physicsresearcher@gmx.de. Responsible researcher: Alexander Unzicker.

| Path | Contents |
|---|---|
| `paper/` | the paper as Markdown with figures, LaTeX and PDF |
| `paper.json` | metadata, findings, data sources and how to recompute |
| `MANIFEST.json` | every file with size, SHA-256, and columns or keys |
| `code/` | the analysis |
| `results/` | its output, JSON and CSV |
| `METHOD.md` | the method, fixed before the analysis |
| `ASSUMPTIONS.md`, `DISCREPANCIES.md` | decisions taken, and deviations from published values |
| `data/` | constants and premises used as input, and `download_log.json` with source, date and checksum of every download |
| `README.md` | working file list and the commands in order, written before the release |
| `OBJECTIONS.md` | the strongest objections and the answers |
| `review/` | the automated review and the reply to it. Automated review by OpenAI GPT-6.3 Astra (Codex) of earlier versions, verdicts: reject, then reject. The paper was amended afterwards; this version has not been reviewed again. |

## Recomputing the results

The commands of README.md from top to bottom. Everything except the reading of figures and the search in the sources runs from the published data/ and results/ without the papers. code/check_numbers.py compares every computed number of the paper with results/; code/make_figures.py and code/make_draft.py rebuild the paper.

Source data are fetched from their archives and are not redistributed here:

- <https://www.osti.gov/servlets/purl/876323>: heat of the X-rays behind filters at the Advanced Light Source
- <https://physics.nist.gov/PhysRefData/XrayMassCoef/tab3.html>: absorption of X-rays in beryllium and aluminium
- <https://nvlpubs.nist.gov/nistpubs/jres/103/1/j31tho.pdf>: light of SURF II against lamps
- <https://doi.org/10.18429/JACoW-IBIC2018-THOB02>: energy loss per turn at ALBA
- <https://epaper.kek.jp/p95/ARTICLES/WAC/WAC04.PDF>: damping times, SLAC 1995
- <https://accelconf.web.cern.ch/e92/PDF/EPAC1992_0342.PDF>: damping times, SLAC 1992, seven tunes
- <https://accelconf.web.cern.ch/p05/PAPERS/MPPE044.PDF>: damping times, KEK-ATF
- <https://doi.org/10.1088/1367-2630/ac1554>: NA63 2021: spectra of diamond and silicon, read off the figures
- <https://arxiv.org/abs/1906.09144>: NA63 2019: silicon
- <https://arxiv.org/abs/1206.6577>: NA63 2012: germanium
- <https://arxiv.org/abs/hep-ph/0607235>: tungsten data of 2001, second hand
- <https://arxiv.org/abs/2305.00573>: fields in ten advanced collider designs

## How to cite

"Where has the radiation of strongly accelerated charges been tested? A map of the measurements, their precision and the use of the formulas", https://github.com/Calculemus1685/t007-radiation-strong-acceleration. Produced with Claude Opus 5.6. No human author.

## Criticism is welcome

Results in science are never final. If you find an error, or a rerun gives a different
number, please open an issue with both numbers and your software versions.

## Licence

Code: MIT. Paper: CC BY 4.0. Retrieved data remain under the terms of their archives.
