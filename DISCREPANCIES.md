# DISCREPANCIES: T007

Phase 1:

- **D1. Topic entry R8 in `shared/QUEUE.md`:** "Energy loss agrees to about 7% for channelled electrons". In the source (NA63 2020, arXiv:2008.10411, Section IV and Table II; New J. Phys. 23, 085001) the 7% is the difference between two calculations
  (energy loss from the Landau-Lifshitz equation with quantum factor, and the integral of the simulated spectrum). It is not measurement against theory and must not enter the table.
- **D2. Fedotov et al. 2022 (arXiv:2203.00019)** speak of proton beams at NA63. The radiation experiments used electrons and positrons.
- **D3. SLC beamstrahlung paper of 1989 (SLAC-PUB-4856):** the scans at SLAC and at INSPIRE contain another paper from page 3 on. Not readable; the later SLC papers are used.
- **D4. Corpus, `holzweg.txt`:** "no general formula" for the radiation of a charge with known acceleration. Wrong for a given path in classical theory. What stays open is the action of the radiation on the path, and strong quantum conditions.

Phase 2:

- **D5. SPS paper, lead ions:** gamma is printed as 113.4. With the mass of lead it is 114.3; with 208 proton masses it is 113.4. Harmless (0.8%).
- **D6. SLC damping ring:** a circle with the printed bending radius of 2.037 m gives 93.1 keV loss per turn at 1.21 GeV, the authors' own calculation is 84.4 keV (10% less), and the damping times follow the 84.4 keV within 2.2%. The papers read do not explain it. A soft edge of the short magnets lowers the loss in this way; for the ring IOTA the source gives 7.6% for the same effect.
  Consequence: for small rings the prediction must be the authors' (with the field shape), never energy and radius alone.
- **D7. SLC damping times, 1985, 0.95 GeV:** the text says both measured values are lower than predicted; the horizontal one is printed as 6.7 ms against 6.4 ms, which is higher. Copied as printed.
- **D8. Vertical damping is slower than calculated in two rings.** SLC 1995 positrons 4.17 +- 0.14 against 3.56 ms (4.4 standard deviations), ATF without wigglers 31.1 +- 0.59 against 28.5 ms (4.4). Horizontal and longitudinal times agree in both. The authors of SLC report unexplained fluctuations and a discrepancy. Same power enters all three directions, so a wrong power is not the obvious reading. **Candidate deviations for phase 3, not judged here.**
- **D9. Accumulator ring of the APS:** 3 to 17 keV per turn observed, 1.72 keV calculated. The authors suspect that the injected energy does not match the ring.
- **D10. NA63 2012, lead glass detector:** 25 to 36% below the calculation from 50 GeV on, 3.5 to 14 standard deviations. The authors blame several photons arriving together; the pair spectrometer in the same run agrees (chi-square 7.99 for 6; our reading gives 8.03).
- **D11. LEP:** the abstract result is printed as +-15.8 MeV, Table 21 has +-15.6 MeV.
- **D12. IOTA, one electron:** after the correction for energy and field shape the longitudinal damping time (1.28 +- 0.06 s) is still longer than the model. No reason in the source.
- **D13. SURF II was about 9% low against a radiometer** according to Foukal and Jauniskis (closed), quoted in nist_jres1998, p. 12, which blames the instrument. Second hand.
- **D14. Own mistake, found by the checks:** the loss formula carried a mass ratio that does not belong there (the loss contains e^2, not the classical radius of the particle). Only the check program was affected, never the table.
- **D15. State file of phase 1:** the lead "Project 8 theory paper gives a prediction for these conditions" did not hold; no such prediction was found.
- **D16 (closed by D33). METHOD section 2 asks for two independent readings of figures.** Done for tungsten (two drawings, within 0.6%) and tested for germanium (chi-square). **Not done for the summed spectra** (NA63 2018, 2019, 2021): read once by code; the ratio depends on the zero line of the axis, not on its scale. The 2021 figures give 46 and 37 points, a few less than drawn.

Phase 3, published predictions recomputed with our own code:

- **D17. NA63 2020, Table II (20 energy losses in aligned crystals): reproduced.** Own simulation (`code/crystal_loss.py`), no adjusted number. Electrons in diamond: 11 of 12 cases, own/printed 0.98 to 1.04. Positrons in silicon: 8 of 8, 0.95 to 1.14 (the printed values are rounded to 1%; the largest difference is 22.8 against 20% at 6.2 mm within 30 microrad). Mean chi within 5% in all 20.
  **One case does not agree:** diamond 1.0 mm, 40 GeV, entry angle below the critical angle: printed 20%, own 32.2 +- 0.3%. The printed value does not fit its neighbours in the same table: chi is higher there than in the two other rows of that crystal, and still the loss is printed as lower (20 against 26 and 24%). A misprint is likely; not confirmed by the authors.
- **D18. Poder 2018, energy loss by the Landau-Lifshitz equation: reproduced.** "About 40%" at gamma 4000, a0 10: own integration through the pulse 39.2%, their closed formula 39.2%. With G: 27.7%.
  **Not reproduced:** the position of the shifted peak. A single electron of 1.2 GeV on the axis ends at 0.87 GeV (LL) and 0.95 GeV (with G); the authors' simulation of the whole beam has 0.78 +- 0.05 and 0.90 +- 0.03, measured 0.96. The two are different quantities (their beam has a broad spectrum up to 2 GeV that feeds the peak). It shows how much the comparison depends on the beam model.
- **D19. Loss in colliding beams (hep-ex/0012055, Table 2, simulated by the authors): partly reproduced.** Own calculation for rigid Gaussian bunches without the mutual focusing: 108 against 125 MeV (NLC), 12.7 against 18 (NLC low), 37.7 against 44 (TESLA), 21.8 against 49 (SLC), 4.3 against 1 (TESLA low).
  The first three are 14 to 30% low, SLC a factor 2.2. Focusing raises the loss and is strongest where both beam sizes shrink, as at SLC; this explanation was not computed. The printed 1 MeV is lower than ours, which focusing cannot explain; the text says the horizontal beta was raised ninefold in both low designs, and that alone lowers 44 MeV to about 5. Not used further.
- **D20. chi of collider designs: reproduced.** 10 printed values between 2.5e-5 and 22466 with the standard formula: 9 within 2%; one is printed as 1 and computed as 1.17 (rounding).
- **D21. FCC-ee loss per turn:** own 0.0342 and 7.41 GeV against printed 0.0346 and 7.47 (1% lower: circle with the arc radius alone).

Phase 3, on D8 (slow vertical damping):

- **D22. By the letter of METHOD section 4, two class A entries exceed the limit for failure:** SLC 1995 positrons, vertical, R 0.854, 4.4 standard deviations; ATF without wigglers, vertical, first set, R 0.916, 4.4. All nine vertical entries of the two rings together: mean R 0.927 +- 0.009. The ten horizontal and longitudinal entries: 0.993 +- 0.016. The seven direct energy entries (SURF II, ALS, ALBA): 1.002 +- 0.010. (Weighted means; errors within one ring are treated as independent, which they may not be. The three ALS values share their 3%.)
  Checks before a failure is claimed: (a) the definition of the time constant is not the cause: the horizontal times use the same one and agree; (b) a wrong radiated power would slow all three directions alike, which is not seen; (c) the sum of the damping rates depends on the power alone. ATF: x+y+z 0.930 +- 0.054, x+y 0.979 +- 0.017, no deviation. SLC positrons: x+y+z 0.937 +- 0.035 (1.8), but x+y 0.916 +- 0.025 (3.4), so for SLC the exchange between the planes does not remove it; (d) SLC: the authors report fluctuations beyond the statistical error from an unknown time-dependent source, and cannot tell instrument from orbit; the camera effect they estimate has the other sign (3% shorter). ATF: the authors call the agreement good and give no reason.
  **Reading:** the power formula is not in question; the vertical damping of these two rings is unexplained. Reported as "limit exceeded, not attributed to the radiation formula", never left out. Points (b) and (c) were thought of after the deviation was seen.
- **D23. METHOD section 5 has no grade for a region that holds only class A or D entries without an error** (proton rings near chi 1e-14, plasma near 1e-12, SLC collisions near 1e-3). They are named "entries without a usable error" and count as not tested.
- **D24. State file of phase 2:** "Phase 4: verdict per approximation and region". The brief of phase 3 asks for the decision now; it is made here, phase 4 varies it.
- **D25. Curves called "Landau-Lifshitz" by NA63 are mixed:** the path loses energy classically, the emitted spectrum is the quantum one. R against such a curve can exceed 1 while the classical formula predicts too much energy (diamond: R 1.458 against the curve, 0.70 against the full classical loss). Both are listed; the text must say which.
- **D26. Slides of Ross (2002) on the beam energy at SLC** seem to hold the measured loss in collision (search summary only). The server asks for a login: not read.

Phase 4, self-examination:

- **D27. Selection in phase 2, corrected.** The SLC paper of 1992 has a second table: horizontal and vertical damping times at seven tunes. Phase 2 entered one setting and mentioned the others in a note. They meet all five conditions of METHOD section 2, so the missing 12 values are now in the main table (104 entries, 44 of class A, 38 with an error).
  Five horizontal and one vertical value exceed the limit for failure; the limit is now exceeded by eight entries instead of two. The vertical mean over all settings is 0.951 +- 0.010 instead of 0.927. The means at the usual settings are kept beside it.
- **D28. Four of ten advanced collider designs had been left out** (barklow2023, Table 1: chi 6, 515, 2, 37). Added. Region V now has four designs, VI seven. No verdict changed.
- **D29. The argument "the sum of the damping rates shows no deviation" (D22c) does not hold for all data together.** Ring by ring only one of ten sums was beyond 3 standard deviations; combined, x+y gives 0.958 +- 0.011 (3.9 standard deviations low), x+y+z 0.940 +- 0.028 (2.1). Replaced by the arguments in OBJECTIONS.md, S1 and E3.
- **D30. SURF II, sign error of phase 2.** Table 2 of nist_jres1998 is headed "SURF-Source", but the text (section 5, Figs. 6 to 8) defines the number as measured over calculated light minus 1. R is 0.989, 1.015, 1.020, not 1.011, 0.985, 0.981. All agree within their errors either way; the mean of the energy entries changes from 1.002 to 0.999.
- **D31. ATF wigglers:** highest field taken as 1.62 T (1000 A); the damping was measured at 600 A, 0.8 T. Only the highest chi of four entries changes.
- **D32. Heat at the ALS depends on the absorption tables:** the three means are 0.95 to 0.99 with those of Biggs, 0.99 to 1.02 with those of NIST, as large as the stated 3%. The authors prefer NIST.
- **D33. Second reading of the summed spectra (closes D16).** Heights from pixels instead of drawing commands: 2019 within 1.3%, 2021 within 1.9% (6.5% against the Landau-Lifshitz curves, which other lines cover in part). Leaving out the first and last two points changes the constant-field ratios of 2019 by 10 to 12%, the others by up to 5%. NA63 2018 (markers without errors) was not read again.
  First version of the pixel program was wrong (it looked beside the figure, which has its own origin on the page).
- **D34. "Covered" for large rings was too strong in phase 3.** Decades hide a factor 2.2 between FCC-ee at 175 GeV and the highest absolute test, and in energy a factor 59.
- **D35. SLC 1985:** the paper also gives a vertical time of 3.4 against 3.45 ms at 1.21 GeV. It is computed from the loss per turn, so it is no second measurement and not entered.

Phase 5, second search for prior work, paper:

- **D36. The 10% of D6 is explained.** Limberg et al., EPAC 1992, p. 682 (source `damping_epac92_0682`): the soft edges of the short magnets lower the loss from 79.7 to 69.7 keV at 1.153 GeV and lengthen the damping times from 3.40 to 3.84 and 3.88 ms. Scaled to 1.21 GeV this is 84.5 keV, against 84.4 of 1985.
  The same paper says that the field data had to be taken into account to explain the measured damping times. So the prediction of 1992 (Table 1 of `damping_slc_epac92`) was improved after a first disagreement, by a measured input, not a fitted one. The entries stay class A; the paper says it. The loss of 1985 already had this value.
- **D37. A published cause for the slow damping:** the same authors attribute the remaining 10% or so to a systematic offset of the orbit by misaligned magnet supports. Not measured independently. Earlier statements "no explanation in the sources" are too strong.
- **D38. The measured loss of 49% (diamond) and 17% (silicon) is inferred, not read off.** `compare.py` multiplies the ratio data/curve with the loss printed in the authors' table. The area under the plotted spectra is smaller: diamond 28.5% of the beam energy; the plotted curves hold 58% (diamond) and 31% (silicon) of the energy in the table.
  Reason: data and curves are shown as the apparatus sees them (na63_2020, description of the second simulation). The stated efficiency for unaligned crystals is about 3/4; the lower shares could not be reproduced from published information. The ratios R are not affected. Said in the paper.
- **D39. Three more closed sources** (Corson 1953; Raimondi et al. 1997; ETL ring 1986): 13 instead of 10. Raimondi et al. measured the loss in SLC collisions (chi about 0.001); by the abstract, beam sizes and bunch lengths were fitted to it: class C, no absolute test. This also closes A18.
- **D40. One more entry on the second list:** SRRC ring, vertical damping 11.7 against 13.75 ms, no error, other damping present. 105 entries. No verdict changed.
- **D41. No erratum found** to the sources used, no E-320 paper, no absolute crystal measurement, no published systematic error of the silicon data of 2019. The search covers titles, abstracts and web results only.
- **D42. In Fig. 4 and Table 3 of the paper the "classical" values of germanium and tungsten are the quantum values times G.** They fall along G by construction. The caption says so.

## Revision after review r1 (2026-12-30)

- **D43. The rescaled "classical" values of germanium and tungsten were no prediction** (supersedes D42 and A29). G at a single chi ignores the spread of the field, the threshold and the energy loss. Matched calculation for tungsten: R 0.11 to 0.025 without loss, 0.44 to 0.52 with it. The old values were off by a factor 1.7 to 2.0 against the version without loss. "5 to 23 times too high" is withdrawn.
- **D44. One silicon setting of 2019 had been left out** (1.1 mm, Fig. 3): R 0.813 +- 0.013. 106 entries, 28 of class B. No verdict changed.
- **D45. Diamond does not miss the quantum calculation:** 3.01 standard deviations with the printed error, 2.0 with the reading error. Quantum misses now 9 of 23, by a different set: four lead glass, five silicon.
- **D46. "Total power to one per cent" was wrong.** SURF II, 82% of the weight, measured one wavelength. Total power: 1.004 +- 0.029.
- **D47. Pulsar corrections from the exact integral:** 8, 16, 36% (before 8, 15, 35 from the fit formula); polar cap 1.4% (before 1.2).
- **D48. "The crystals contradict the classical formula of the pulsar models" is withdrawn.** No crystal datum tests the classical power directly below chi 0.3 with useful precision; the values 0.76 and 0.70 are inferred.
- **D49. The published quantum curve for germanium holds for constant electron energy.** Own calculation: the loss lowers it by 9 to 24%.
- **D50. The silicon deficit goes with the beam, not mainly with the thickness:** 0.813, 0.831, 0.814 for 1.1, 4.2, 6.2 mm at 85 microrad; 0.932, 0.891 for 2.0, 6.2 mm at 100 microrad. NA63 2020 reports a tilt of the 85 microrad beam. Indicated, not shown.

## Revision after review r2 (2026-12-31)

- **D51. "Total power 1.004 +- 0.029" was no measurement of the total power** (supersedes D46). The block at the ALS stood behind 254 micrometres of beryllium and further filters. Printed heat over unfiltered power: 42% (1.9 GeV), 19% (1.5 GeV), 2.4% behind the thickest filter. Own transmission through beryllium and aluminium agrees with nine printed predictions within 0.15% (`code/heat_share.py`).
  The entry had the note "with filters, so only the hard part of the spectrum" since phase 2; the paper said "the whole spectrum or most of it", which is wrong. The whole loss with an error: ALBA, 1.04 +- 0.10.
- **D52. The 3% of the heat contain no error of the prediction.** Other absorption tables: -3.2%. 1% more field: +1.9 to +4.3%. No error of the field is printed.
- **D53. "Silicon needs energy loss whatever the height" was too strong.** It holds for one shared height per beam. The mean entry angles differ from run to run (27, 62, 7 and 70, 50 microrad). With an independent 5% per run chi-squared falls from 57 and 77 to 6.1 and 6.3; exclusion at three standard deviations needs less than 3.4 and 4.1%.
- **D54. New support for energy loss: shape of the diamond spectrum**, height free, 2 to 42 GeV, 22 degrees of freedom: 432 without loss, 96 with factor G, 23 photon by photon. Over all points 590, 336, 176 for 36: none fits. The statement "no crystal separates (3) and (4)" now refers to the summed energy only.
- **D55. Shape of the silicon spectra decides nothing:** the calculation with loss has the smaller chi-squared in all five, but neither fits (197 to 1032 for 41 to 43 degrees of freedom with loss, 2 to 42 GeV).
- **D56. Germanium background:** one run without crystal at 120 GeV, share 1/1.125, used at all energies. Tested by variation; result against the classical formula unchanged, height of the quantum calculation uncertain by 7 to 9% per percentage point.
- **D57. Rule for inclusion against classes C and D.** METHOD section 2 asks for a given field and for a number; class C does not fully meet the first, class D not the second. They are in the main table for context and never count as a test. The paper now says so. No entry moved.
- **D58. One data point of the diamond figure had been read as two** (corrects the numbers in D16, D45 and D54). `read_figures.py` joined the two halves of an error bar by their rounded x; at 27.82 GeV the halves fell on different sides of a rounding edge. Read: 0.185 +- 0.012 and 0.161 +- 0.012; right: 0.173 +- 0.023. The same happened twice in the silicon figure of 2021 (46 points, right 44). The bars are now joined by distance; the other figures read with error bars were checked and have no such case.
  Shape of the diamond spectrum, now 21 degrees of freedom: 346 without loss (was 432), 75 with factor G (96), 20 photon by photon (23); all points 517, 301, 174 for 35. Diamond against the quantum calculation: 2.9 standard deviations with the printed error (was 3.01), 2.0 with the reading error. Summed energies change by less than 0.01%, their statistical errors by 1 to 4%. No count and no conclusion changes.
