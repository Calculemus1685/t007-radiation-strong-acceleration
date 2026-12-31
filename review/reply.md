# Reply to the second review (T007-r2), 31 December 2026

One headline result changed: the whole radiated power is tested to 10%, not to 3%. The 3% belong to X-rays behind filters. The proof that electrons lose energy along their path now rests on the shape of a diamond spectrum; silicon supports it only under a condition.
The map, the seven gaps, the 13 of 17 classical misses and the 9 of 23 quantum misses are unchanged. The reviewer is right on both necessary corrections. Section, table and figure numbers refer to the revised paper (19 pages).

## 1. The heat measurement saw only part of the light: right, corrected

**Checked** in the Sandia report (Eq. 1, Table 1, p. 20, Appendices B and C, read on the page images) and by our own calculation (`code/heat_share.py`, `results/heat_share.json`). We sent the classical spectrum through 254 micrometres of beryllium and the aluminium filters, with the NIST absorption tables. Nine printed predictions come out within 0.15%.

| | share of the radiated power that reached the block |
|---|---|
| 1.9 GeV, beryllium only | 42% |
| 1.5 GeV, beryllium only | 19% |
| 1.9 GeV, thickest filter | 2.4% |

Our sentence that the heat covers "the whole spectrum or most of it" was wrong. The 3% is also only the error of the heat. The older absorption tables lower the result by 3.2%, and 1% more magnetic field would raise the heat by 1.9 to 4.3%.

**Changed.**
- Section 4 is rewritten and has a new title. The whole loss comes first and stands alone: ALBA, 1.04 +- 0.10. The X-ray part follows as an absolute test of filtered X-ray power, with the shares above and what its error leaves out.
- Eq. (2), 1.004 +- 0.029, is now called a common factor under an assumed shape of the spectrum, transmission and geometry, and labelled "indicated".
- The third argument on the damping times is conditional: the heat speaks against a power 7% too low only if the spectrum has its calculated shape, and ALBA cannot exclude 7%.
- Opening, abstract, Table 2, Sections 7 and 8, conclusion and `paper.json` follow. The conclusion names a loss per turn measured to 1% as one of four measurements that would help most.
- Added variation: without the heat and the light at 250 nm, no gap closes and none opens.

## 2. Silicon needs a condition: right, corrected, and a stronger test added

**Checked** in Wistisen et al., Table I: the mean entry angles are 27, 62 and 7 microrad (85 microrad beam) and 70 and 50 microrad (100 microrad beam), as the reviewer says. One shared height does not cover an error of the response from run to run. With an independent error of 5% per run we find chi-squared 6.1 (two degrees of freedom) and 6.3 (one) for the calculation without loss. The reviewer has 6.42 and 6.56. We did not trace the small difference; both numbers lead to the same conclusion.

**Changed.**
- "Whatever the height" is gone for silicon. The paper gives the angles, the error rule and the limit: the calculation without loss is excluded at three standard deviations as long as the error from run to run stays below 3.4 and 4.1%. Label: "indicated".
- Summed energies and shapes of spectra are now separate. New test: the shape of one spectrum with a free height, where neither the height nor a difference between runs enters.
  - Diamond, 2 to 42 GeV, 21 degrees of freedom: 346 without loss, 20 photon by photon; with 5% added to each point 203 and 14. This carries the statement that electrons lose energy ("holds up"). The paper names what it assumes: that the simulated response has the right dependence on photon energy. Over the whole range no calculation fits.
  - Silicon: the calculation with loss has the smaller chi-squared in all five spectra, but neither fits. We call this support, not proof.
- The same test prefers photon by photon to continuous loss in diamond (20 against 75). The sentence that no crystal separates the two now refers to the summed energy.
- The silicon case is described with positrons in the text and in Table 3.

## 3. Background of the germanium data: right, added

**Checked** in Andersen et al., section on background: one run without the crystal at 120 GeV, a share of 1/1.125, used at all energies; 0.46% against 0.87% of a radiation length.

**Changed.** New paragraph in Section 5 with both assumptions and the formula. One percentage point in the share moves the common height of the quantum calculation from 0.92 to 1.00 or 0.85. The classical formula with loss would need a share of 97% instead of 89%. For every share we tried within four points it misses the same four of six energies. The probabilities are now described as tail areas under the stated error model.

## 4. Definition of chi: right, defined

**Checked.** Our mean for germanium and tungsten is taken at the energy of entry, for diamond and silicon along the path. Along the path tungsten at 243 GeV has 4.85 instead of 6.09; the reviewer finds 4.87.

**Changed.** Section 2 defines the mean for each material and gives the size of the difference (up to 7% for germanium, 16 to 20% for tungsten). Table 3 and Figure 4 repeat it, and the caption gives the sideways shifts of the symbols. The conclusion names the cases measured and says that a limit such as 0.3 depends on the convention: the lowest case is 0.32 weighted with the power, 0.24 as quoted by the source. We kept the values themselves.

## 5. How errors are counted: right, added

A new paragraph in Section 2 states that damping times are tested on the time, gives the reading errors (silicon 1.1%, diamond 1.9%, tungsten 0.5%, germanium none) and defines the common error as an addition to the error of R. The caption of Figure 4 says that the reading error is not drawn.

## 6. Selection and labels: right, corrected

- Section 2 says that the 11 fitted entries and the 9 without a number do not meet all five conditions, are listed for context and never count as a test.
- Section 7 says which gaps survive when one place is left out (all seven), and that without ALBA the highest absolute test drops from 1.9e-6 to 1.1e-6.
- The conditional power and the vertical damping carry labels. The four levels E1 to E4 are listed with examples.

## 7. Attribution and sources: followed, one point left as it is

- Eleven of the 13 unread sources now have an identifier; for two we found none, and the paper says so. All are marked "not retrieved".
- "Who did what" names the production model again and says which versions were reviewed.
- **Left as it is:** the wording of the review credit in the footnote and of the closing note. Both are fixed by house rules.

## Found on the way

**A reading fault of our own, corrected.** Our program had read one point of the diamond figure as two: the halves of its error bar were joined by a rounded position. At 27.82 GeV the value is 0.173 +- 0.023, not 0.185 +- 0.012 and 0.161 +- 0.012. The silicon figure of 2021 had two such points. The other figures read with error bars have none. The reader is repaired (`code/read_figures.py`), everything was calculated again, and Figure 3 is redrawn. The shape test above holds the corrected numbers. Diamond now lies 2.9 standard deviations below the quantum calculation with the printed error alone, not 3.01 as in the reviewed version; with the reading error it stays at 2.0. No count and no conclusion changes.

The classical values for germanium and tungsten are the measured value over the printed quantum curve, times the ratio of our classical to our quantum result. The reference drops out of this ratio. The reviewer could not identify it from the text; Section 5 now states it.

# Earlier reply: review of 30 December 2026 (T007-r1)

The map has not changed: every absolute test with an error that we could read lies between chi 1.6e-7 and 1.9e-6, and above chi 10 we found designs but no measurement. The classical values for germanium and tungsten were wrong and have been replaced by a proper calculation: the classical formula with energy loss predicts 2 to 4.5 times too much in 13 of 17 comparisons, not "5 to 23 times" too much.
Three statements were too strong and are corrected: that 18 of 22 comparisons exclude the classical formula, that the total power is confirmed to one per cent, and that crystals contradict the classical formula used for pulsars.
The reviewer is right on all four necessary corrections. Section, table and figure numbers refer to the revised paper (17 pages).

### 1. "Classical" comparisons did not test the classical formula: right, corrected

**Checked.** The diamond and silicon curves use quantum emission without energy loss (Wistisen et al., pp. 3 and 4). For germanium and tungsten we had multiplied the quantum ratio by G at a single chi. That is no prediction for a field that varies across the crystal, with a threshold and energy loss.

**New calculation** (`code/matched.py`, `results/matched.json`). Classical and quantum predictions for the same field distribution, thickness, photon threshold and reference, with the parameters printed by the sources and nothing adjusted. The quantum version meets the printed curves within 1.5% for tungsten and at 0.89 to 1.24 for germanium from 20 GeV up; this difference enters as an error.

| | old, rescaled | new, without loss | new, with loss |
|---|---|---|---|
| tungsten, R | 0.22 to 0.04 | 0.11 to 0.025 | 0.44 to 0.52 |
| misses by more than 3 standard deviations | in the 18 of 22 | 14 of 17 | 13 of 17 |
| the same with 15% common error | | 13 | 13 |
| the same with 30% common error | | 4 | 0 |

A milder classical version, without photons above the beam energy, misses 11 of 17, and its dependence on energy is wrong in tungsten.

**Changed.**
- Section 5 now asks three separate questions, each with its own prediction: the classical formula (germanium, tungsten), the loss of energy along the path (diamond, silicon), the quantum calculation (all). Figure 4 and Table 3 are redrawn accordingly. The rescaled values are gone, also from the abstract, Section 7, the conclusion and `paper.json`.
- chi as quoted by the source (a path mean, chi_s or a rule of thumb) is named as such in Section 2. Table 3 and Figure 4 add the mean weighted with the radiated power, calculated the same way for all.
- Section 6: no crystal datum tests the classical power directly at the chi of pulsars with useful precision (germanium at 10 GeV: 1.3 +- 0.8 and 7 +- 13). The correction there is said to rest on theory, supported but not proven by crystals.
- The spectrum in Fig. 12 of the germanium paper is cited as further evidence for quantum effects.

**Found on the way.** The printed germanium curve holds for constant electron energy. By our calculation the loss lowers it by 9 to 24%. Two of the four lead-glass misses would then disappear. The paper says so and keeps the printed curve in the counts.

### 2. Counts, omitted setting, error model: right, corrected

**Checked.** Diamond is off by 3.01 standard deviations with the unrounded printed error and by 2.0 with the reading error of the figure. It is no longer counted. The fifth silicon setting (1.1 mm) had been left out without a reason. It is now read from Fig. 3 of the source, twice, by two methods: R = 0.813 +- 0.013.

**Changed.**
- Section 2 gives the rule for inclusion and says that all printed settings are entered. The table has 106 entries.
- Table 3 lists the deviation of the quantum calculation in standard deviations, with the reading error. It misses 9 of 23 comparisons (four lead glass, five silicon); 1 with a common error of 10%, none with 15%, or one if the 15% are scaled with the measured value.
- The counts are called descriptions of single points that are not independent.
- New joint test with one common factor for each data set. Tungsten: 1.007 +- 0.031 for the quantum calculation, 0.489 +- 0.016 for the classical one with loss. With a common error of 15% the classical result has a probability of 0.014 in tungsten and 1.4e-4 in germanium; with 30% it is 0.34 in tungsten. The paper states what this means: the classical formula could be saved only by heights wrong by factors of 2.0 and 3.5.
- Silicon needs energy loss whatever the common height: chi-squared 57 (three points) and 77 (two points) without loss, 1.3 and 4.4 with it.

### 3. Total power and light at one wavelength mixed: right, corrected

**Checked** in Thompson et al., Tables 1 and 2: spectral irradiance at 250 nm. This one site carried 82% of the weight in 0.996 +- 0.012.

**Changed.**
- Section 4 separates the two. Total power (heat at the ALS, loss per turn at ALBA): **1.004 +- 0.029**. Light at 250 nm: 0.994 +- 0.013, with the 1% of the ring that is common to the three lamps counted once.
- The combined value stays, with its assumption (a wrong formula shifts all by the same factor), the weights 82, 16 and 1%, and the remark that it is no measurement of the total power to 1%.
- The paper says that the best precision and the highest field come from different places.
- Opening, abstract, heading of Section 4, argument 3 on damping, conclusion and `paper.json` follow.

### 4. Rules for regions, coverage and transfer: right, corrected

**Checked.** METHOD.md judges region I decade by decade. The paper had not said so, and without that the count of seven could not be followed.

**Changed.**
- Section 2 states three rules separately: when a region is tested, when a formula is in use, and when a use is covered directly or only by transfer.
- Section 7: five cases lie above region I (colliding beams in III, V and VI, pulsars in II and III). Two more, circular collisions and proton rings, lie inside region I and exist only by the decade rule. No case was added or removed.
- Section 6: FCC-ee at 175 GeV is "not covered directly"; it lies a factor 2.2 above the highest absolute test, LEP 2 a factor 1.9.
- Statements that nothing was measured are limited to the sources surveyed. Section 2 gives the databases, the number of queries and the conditions for inclusion; `data/search_log.json` lists every query.

### 5. Beam geometry and detector response: right, added

**Checked** in Nielsen et al. 2020, pp. 11 to 13. The tilt of the 85 microrad beam and the difficulty of simulating the full beam are confirmed.

**Changed.** Section 5 reports both. Our data add a hint: the deficit is the same for crystals of 1.1, 4.2 and 6.2 mm in that beam (0.813 to 0.831), although the energy loss matters 5% in the thinnest and 21% in the thickest. This points to the apparatus. The paper calls it indicated, gives the two points of the other beam that differ by about two standard deviations, and names no proven cause. The angular selection (35 microrad for diamond, 30 for silicon, for the incoming particles) and the assumption behind the 49% are stated. The 17% for silicon is not in the paper; the ratio 0.76 that follows from it carries the same reservation.

### 6. Field gradient and pulsar values: right, corrected

Section 2 gives the condition that the field must change little over hbar/mc in the rest frame. The pulsar values are now 8, 16 and 36%, from the exact integral instead of a fit formula. The polar cap changes from 1.2 to 1.4%.

### 7. Kinds of evidence, labels, identifiers, contributions: followed, with one exception

- Section 2 says which numbers are calibrated readings, which need the theory of the ring, which depend on a simulated detector and which are fitted.
- Labels were added where a headline claim had none.
- Ten references now have a DOI, each checked at Crossref. For the other conference papers and reports we found none. `data/arxiv_versions.json` lists the versions of the arXiv papers.
- A paragraph "Who did what" stands under data and code availability.
- **Not changed:** the closing note. Its wording is fixed by a house rule.

DISAGREEMENT: none
