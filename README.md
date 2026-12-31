# T007: where the radiation of strongly accelerated charges has been tested

Status: paper reviewed twice and revised (`report/draft.pdf`, `report/REPLY.md`), not published.

- `METHOD.md`: coordinates, rules, limits, conditions of support; frozen.
- `ASSUMPTIONS.md`, `DISCREPANCIES.md`: decisions and corrections.
- `code/sources.csv`: all sources with address; "NOT READ" where access failed.
- `data/download_log.json`: address, date, bytes and SHA-256 of every file.
- `data/measurements.json`: the measurements, typed in with source and page.
- `data/figures.json`: axes, colours and pages of the figures that are read by code.
- `results/measurements.csv`, `.json`: the table with chi, acceleration, force ratios and region.
- `results/figure_readings.json`: points and spectra read from figures.
- `results/coordinate_checks.json`: computed numbers against printed ones.
- `data/crystal_inputs.json`, `data/uses.json`: inputs of phase 3, with sources.
- `results/crystal_loss.json`, `published_predictions.json`: published predictions recomputed.
- `results/matched.json`: classical and quantum predictions for germanium and tungsten under the same conditions.
- `data/search_log.json`: every search query. `data/arxiv_versions.json`: versions of the arXiv papers.
- `results/ranges_of_use.json`: chi where the formulas are used.
- `results/comparison.json`, `.csv`: R for each approximation, grades per region, conditions, damping sums.
- `results/variations.json`, `second_reading.json`: self-examination. `OBJECTIONS.md`: the strongest objections and the answers.
- `results/paper_numbers.json`, `source_checks.json`: the two checks.
- `data/ring_model.json`: the SLC ring calculated with two shapes of the magnet field.
- `results/case_spectrum.json`, `silicon_spectra.json`, `figure_values.json`: the diamond case and the five silicon spectra point by point; numbers computed with the figures.
- `data/heat_inputs.json`, `results/heat_share.json`: which part of the light heated the block at the Advanced Light Source.
- `code/draft_template.tex`, `make_draft.py`, `make_figures.py`: the paper; `report/paper.json`: its metadata.

Commands, from this directory, Python 3 with numpy, scipy, mpmath, matplotlib and pillow; `read_figures.py` needs `pdftocairo` (poppler):

    python code/fetch_literature.py [key ...]   # fetches papers to literature/ (not published)
    python code/coordinates.py                  # writes data/coordinates.json, 15 s with 8 processes
    python code/read_figures.py                 # needs the papers
    python code/build_table.py                  # works without the papers
    python code/check_coordinates.py            # 60 checks; ends with an error if one is unexplained
    python code/crystal_loss.py                 # about 100 s with 10 processes; --quick: rough check, writes nothing
    python code/published_predictions.py        # 4 s; needs results/measurements.json
    python code/matched.py                      # 7 s with 9 processes; needs results/figure_readings.json
    python code/heat_share.py                   # 1 s
    python code/compare.py                      # 1 s
    python code/case_spectrum.py                # needs the papers na63_verif2021 and na63_2019
    python code/variations.py                   # a few seconds; variations of coordinates, inclusion and errors, tests of the crystal data
    python code/arxiv_versions.py               # needs the papers
    python code/second_reading.py               # 10 s; needs the papers and pdftoppm
    python code/check_sources.py                # needs the papers; are the typed numbers in the sources?
    python code/make_figures.py                 # 5 s; report/figures/*.pdf and results/figure_values.json
    python code/check_numbers.py                # every computed number of the paper (code/paper_claims.txt) against results/
    python code/make_draft.py                   # writes report/draft.tex and report/paper.json, runs check_numbers.py first
    cd report && latexmk -pdf draft.tex

Units in the table: `unit` belongs to value, error and prediction; `a_m_per_s2` is the acceleration in the rest frame; `R` is measured over predicted power (for damping times: predicted over measured time).
