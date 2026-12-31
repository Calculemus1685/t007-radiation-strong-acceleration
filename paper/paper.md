---
title: Where has the radiation of strongly accelerated charges been tested? A map of the measurements, their precision and the use of the formulas
field: electrodynamics
further_fields: [particles, astrophysics]
abstract: >
  We map the measurements of the energy radiated by accelerated charges, and of its
  reaction on their motion, against \(\chi\), the field in the rest frame of the charge
  in units of the critical field. The table has 106 entries from openly accessible
  sources. A test is called *absolute* if nothing in the prediction was obtained from
  the radiation under test. All 38 absolute entries with a stated error, from five
  places, lie between \(\chi=1.6\times10^{-7}\) and \(1.9\times10^{-6}\) (demonstrated
  for these sources). There the whole loss per turn is \(1.04\pm0.10\) of the classical
  value (holds up). The heat of X-rays behind filters, at most 42% of the power, agrees
  within its error of 3%, and light at 250 nm within 1.3%. Only if the spectrum has its
  calculated shape do heat and loss together test the power to 3%. From \(\chi=0.0116\)
  to 4.86, crystal experiments measure relative to an unaligned sample. For tungsten
  and germanium we calculated the classical prediction for the same field distribution
  and detection threshold as the quantum one. The classical theory with energy loss is
  off by more than three standard deviations in 13 of 17 comparisons, also with a
  common error of 15% (holds up). The shape of the spectrum from diamond requires
  energy loss along the path, whatever the height of the scale (holds up). Silicon
  supports this if the response of the apparatus changed by less than about 3% from run
  to run. The quantum calculation is itself missed in nine of 23 comparisons with the
  printed and reading errors, and in none with 15%. Colliding-beam designs use the
  quantum formula at \(\chi\) up to 22,466; above 10, where seven designs lie, we found
  no measurement. Pulsar models use the classical formula up to \(\chi\approx0.1\) near
  the star, where quantum theory gives up to 36% less power. Vertical damping times in
  two rings give \(0.927\pm0.013\) of the calculated rate (indicated); two exceed our
  limit for failure. Damping times in one of these rings change by a factor of 2.5 with
  a setting that leaves the power unchanged, so we do not attribute the deviation to
  the radiation formula.
keywords: [synchrotron radiation, radiation reaction, strong-field QED, quantum parameter chi, Landau-Lifshitz equation, beamstrahlung, aligned crystals, damping ring, storage ring, pulsars]
licence: CC BY 4.0
language: en
provenance:
  model: Claude Opus 5.6
  tool: Claude Code
  operator: Alexander Unzicker
  method: >
    Published measurements of radiated energy and damping were collected from openly
    accessible sources, each with its conditions, error, prediction and the origin of its
    height, and placed on a common scale chi (field in the rest frame over the critical
    field). Classes, limits, conditions for a verdict and ten variations were written
    down (METHOD.md) before any ratio was computed, but with knowledge of the main
    published results. Tests added later are marked. Classical predictions for germanium
    and tungsten were calculated for the same field distribution, detection threshold,
    thickness and reference as the published quantum ones (added after the first review).
    The share of the light that reached the calorimeter, the shape of the diamond and
    silicon spectra, an error from run to run in silicon and the background of the
    germanium data were tested after the second review. Automated review by OpenAI
    GPT-6.3 Astra (Codex) of earlier versions, verdicts: reject, then reject. The paper
    was amended afterwards; this version has not been reviewed again.
  human_review: false
reproducibility:
  data:
    - url: https://www.osti.gov/servlets/purl/876323
      what: heat of the X-rays behind filters at the Advanced Light Source
    - url: https://physics.nist.gov/PhysRefData/XrayMassCoef/tab3.html
      what: absorption of X-rays in beryllium and aluminium
    - url: https://nvlpubs.nist.gov/nistpubs/jres/103/1/j31tho.pdf
      what: light of SURF II against lamps
    - url: https://doi.org/10.18429/JACoW-IBIC2018-THOB02
      what: energy loss per turn at ALBA
    - url: https://epaper.kek.jp/p95/ARTICLES/WAC/WAC04.PDF
      what: damping times, SLAC 1995
    - url: https://accelconf.web.cern.ch/e92/PDF/EPAC1992_0342.PDF
      what: damping times, SLAC 1992, seven tunes
    - url: https://accelconf.web.cern.ch/p05/PAPERS/MPPE044.PDF
      what: damping times, KEK-ATF
    - url: https://doi.org/10.1088/1367-2630/ac1554
      what: "NA63 2021: spectra of diamond and silicon, read off the figures"
    - url: https://arxiv.org/abs/1906.09144
      what: "NA63 2019: silicon"
    - url: https://arxiv.org/abs/1206.6577
      what: "NA63 2012: germanium"
    - url: https://arxiv.org/abs/hep-ph/0607235
      what: tungsten data of 2001, second hand
    - url: https://arxiv.org/abs/2305.00573
      what: fields in ten advanced collider designs
  code:
    - url: https://github.com/Calculemus1685/t007-radiation-strong-acceleration
      what: the analysis code that produced every number and figure here
  environment: Python 3.12, numpy, scipy, mpmath, matplotlib, Pillow; curl, pdftotext, pdftocairo, pdftoppm, latexmk; 12 cores, about 3 minutes in total
  recompute: >
    The commands of README.md from top to bottom. Everything except the reading of
    figures and the search in the sources runs from the published data/ and results/
    without the papers. code/check_numbers.py compares every computed number of the paper
    with results/; code/make_figures.py and code/make_draft.py rebuild the paper.
ethics: true
---

# In plain words

A charge that is accelerated emits light and loses energy. The formulas for this are used every day to design particle accelerators and to model pulsars. We asked how strongly a charge has been accelerated in experiments that really test these formulas, and whether the formulas are also used beyond that range. The answer has two parts. In ordinary electron storage rings the formulas are confirmed where they were measured: the whole energy lost in one turn to ten per cent, the X-ray part of the light to about three, and the light at one colour to a little over one. But every such independent test that we could read was made at weak fields, ten thousand to a few million times below those expected in planned linear colliders.
In between there are good experiments with crystals. They measure relative to a comparison sample and do not fix the absolute amount of light. Within that limit they are clear at the stronger fields: the older classical formula predicts two to five times the radiation that was seen, and the quantum formula fits much better. For the most extreme collider designs we found no measurement of any kind. Untested does not mean wrong. Some crystal data lie 7 to 36% below the quantum formula, more than their printed errors; for silicon the pattern points to the apparatus, not to the radiation. Damping in two storage rings came out slower than calculated; the cause is not settled, and there is reason to look for it in the rings.

We map the measurements of the energy radiated by accelerated charges, and of its reaction on their motion, against \(\chi\), the field in the rest frame of the charge in units of the critical field. The table has 106 entries from openly accessible sources. A test is called *absolute* if nothing in the prediction was obtained from the radiation under test. All 38 absolute entries with a stated error, from five places, lie between \(\chi=1.6\times10^{-7}\) and \(1.9\times10^{-6}\) (demonstrated for these sources).
There the whole loss per turn is \(1.04\pm0.10\) of the classical value (holds up). The heat of X-rays behind filters, at most 42% of the power, agrees within its error of 3%, and light at 250 nm within 1.3%. Only if the spectrum has its calculated shape do heat and loss together test the power to 3%. From \(\chi=0.0116\) to 4.86, crystal experiments measure relative to an unaligned sample. For tungsten and germanium we calculated the classical prediction for the same field distribution and detection threshold as the quantum one. The classical theory with energy loss is off by more than three standard deviations in 13 of 17 comparisons, also with a common error of 15% (holds up). The shape of the spectrum from diamond requires energy loss along the path, whatever the height of the scale (holds up). Silicon supports this if the response of the apparatus changed by less than about 3% from run to run. The quantum calculation is itself missed in nine of 23 comparisons with the printed and reading errors, and in none with 15%.
Colliding-beam designs use the quantum formula at \(\chi\) up to 22,466; above 10, where seven designs lie, we found no measurement. Pulsar models use the classical formula up to \(\chi\approx0.1\) near the star, where quantum theory gives up to 36% less power. Vertical damping times in two rings give \(0.927\pm0.013\) of the calculated rate (indicated); two exceed our limit for failure. Damping times in one of these rings change by a factor of 2.5 with a setting that leaves the power unchanged, so we do not attribute the deviation to the radiation formula.

# 1. The question

An accelerated charge radiates. For a charge on a *given* path, classical electrodynamics fixes the radiation completely, and the formulas of Larmor and Liénard give its power. The formulas in use are nevertheless approximations, for two reasons. The energy radiated is taken from the charge, so the path is not given but changed by the radiation; the usual description is the equation of Landau and Lifshitz. And in strong fields a single photon can carry away a large part of the energy; then quantum theory predicts less power than the classical formula.

We ask three things. *At which fields has the radiated energy, or the force it exerts, been measured, how precisely, and against which approximation? Where is nothing measured? And are the approximations used outside the tested range?*

#### What was known.

Maps of strong-field experiments exist. Blackburn shows laser and crystal experiments in the plane of laser strength and \(\chi\) [1]; similar figures are in the reviews of Fedotov et al. [2] and Sarri et al. [3]. They show where experiments were done. They do not show how precise the tests were or whether the height of the radiation was measured independently, and they contain no storage ring and no range of use. Esberg and Uggerh{\o}j asked our question for colliding beams and answered that the theory can be trusted, on the basis of crystal data [4].
Reviews of theory and experiment are [5, 6]; Blackburn discusses the uncertainty of the predictions [7].

#### What this paper adds.

We found no map that shows precision, normalisation and ranges of use together. This paper gives one, with every entry traced to its source. How we searched is described in Section 2. We found no erratum to the sources we rely on. We used only sources that anyone can open; 13 others that matter are listed in Appendix B as not read. “Nothing was measured” always means: nothing in the sources we found and could open.

# 2. How the tests are compared

#### The coordinate.

In the rest frame of a fast charge the field of a magnet or crystal appears enlarged by the Lorentz factor \(\gamma\). We write

\[ \chi=\frac{\gamma E}{E_c}=\frac{\hbar a}{mc^3},\qquad E_c=\frac{m^2c^3}{e\hbar}=1.3233\times10^{18}~\mathrm{V/m}\ \text{for the electron}, \]

for a field \(E\) across the motion; \(a\) is the acceleration in the rest frame and \(m\) the mass of the particle itself. For an electron, \(\chi=1\) means \(a=2.327\times10^{29} \mathrm{m/s^2}\). Accelerator physicists write \(\Upsilon\) for the same quantity. Where a source allows it we use the mean of \(\chi\) over the path. In a crystal a single number is a makeshift: the field changes from place to place, and the sources quote different things, a mean over the path (silicon, diamond), a scale \(\chi_s\) of the field near the row of atoms (germanium), or a rule of thumb (tungsten). On the map we use \(\chi\) as quoted. In Table 3 and Figure 4 we add one kind of mean for all, \(\chi_P\), weighted with the radiated power at each point. We calculated it, with quantum power, for silicon with classical power. For germanium and tungsten \(\chi_P\) is the mean over the field that evenly spread electrons see at the energy with which they enter. For diamond and silicon it is the mean along the simulated paths, with the loss of energy included. Averaged along the path, \(\chi_P\) of germanium would be up to 7% lower and that of tungsten 16 to 20% lower (4.9 instead of 6.1 at the highest energy). Any limit in \(\chi\) that we quote depends on this convention.

#### Four approximations.

(1) Classical power, no back-reaction on the path. (2) Classical power, with the loss acting back as in the Landau–Lifshitz equation. (3) The same, with power and force multiplied by the quantum factor \(G(\chi)\), the ratio of quantum to classical power in a constant field. (4) Photon by photon, with random emission. We computed \(G\) from the integral in [1]: it is 0.994, 0.945, 0.655, 0.182 and 0.0187 at \(\chi=0.001\), 0.01, 0.1, 1 and 10. We divide the map where \(G\) has fallen by 1%, 10% and 50%, and at \(\chi=1\) and 10. This gives the regions I to VI of Table 1.

#### How strong is the back-reaction?

Two ratios of the radiation force to the applied force must be kept apart. In the laboratory it is \(\frac23\alpha\gamma\chi\) and can be large; it tells how strongly the motion is damped. In the rest frame it is \(\frac23\alpha\chi\), only 0.00486 at \(\chi=1\). The Landau–Lifshitz equation needs the second to be small, and in addition a field that changes little, in the rest frame, over the length \(\hbar/mc\) [1]. The size of \(\chi\) alone therefore does not settle whether it applies. In the same way \(G(\chi)\) holds only if the field is nearly constant while a photon is formed; the authors of the silicon data of 2019 had to go beyond this [26].

#### What counts as a test.

The central distinction is where the height of the prediction comes from.

- [A:] *absolute*: every quantity in the prediction was obtained without using the radiation under test.
- [B:] *relative*: the height comes from another process, for example from ordinary bremsstrahlung in the same crystal turned out of alignment.
- [C:] *fitted*: a quantity was adjusted that can imitate a change of the power, for example the laser strength or the bending radius.
- [D:] *no number*: agreement or disagreement is stated without a number that can be checked.

These classes say where the height comes from. They do not say how far the number is from the instrument, for which we use four levels.

- [E1:] *a calibrated reading*: light compared with calibrated lamps; the temperature rise of the metal block.
- [E2:] *a reading turned into the result by accepted theory*: the heat behind filters compared with a spectrum (tables of X-ray absorption); the loss per turn from the arrival time of a bunch (theory of the orbit); a damping time (theory of the ring); the ratios for germanium and tungsten (subtraction of a background).
- [E3:] *a parameter of a fit*: LEP and the laser results.
- [E4:] *a comparison with a simulated apparatus*: the spectra of silicon and diamond.

We list \(R\), the measured power divided by the predicted one; for damping times it is the predicted time over the measured time.

#### How errors are counted.

For energies the deviation is \((R-1)\) over the error of \(R\). For damping times it is taken on the time itself, measured minus calculated over the printed error; near three standard deviations this matters, since a value that is 2.9 in time can be 3.0 in \(R\). For the crystals the error contains the printed one and that of our reading, which is 1.1% for silicon, 1.9% for diamond and 0.5% for tungsten; for germanium, read once, none was added to printed errors of 4% and more. Where the classical value is our own calculation, its error is included. A “common error” of 15% means 0.15 added in quadrature to the error of \(R\), that is 15% of the prediction.

#### Three rules, kept apart.

*Testing a region.* A region counts as *tested* if it holds an absolute entry with an error of at most 10%, or two independent ones with at most 30%. A formula *fails* a test if \(R\) differs from 1 by more than three standard deviations and by more than 2%. An entry without a stated error is shown but is no test. Region I spans many powers of ten, so there the rule is applied to each decade of \(\chi\) separately. *Use.* A formula is in use in a region, or decade, if at least two published designs or models apply it there. Uses of different kind are counted separately. *Transfer.* A use is covered directly if its \(\chi\) lies between absolute tests. If it only shares the decade or region with a test, or if the test was made on another machine at another energy, the step from one to the other is theory, namely that the power in a constant field depends on \(\chi\) alone. We say where this step is made.

#### Fixed in advance.

These rules, the limits and ten variations of them were written down before any value of \(R\) was computed. The main published results were known to us by then, so the choice was not blind. Whatever was thought of later is marked with a dagger (\(^\dagger\)). The classical predictions for tungsten and germanium, the comparison with one common height and one silicon spectrum were added after an automated review of the first version. The share of the light behind the filters, the tests of the shape of the spectra, the error from run to run and the test of the germanium background were added after a second one.

#### How we searched.

In two rounds, both on 30 December 2026, we used 73 queries to a web search engine, 8 to arXiv and 37 to INSPIRE, and followed the references of what we found. The terms cover radiation reaction, energy loss per turn, damping times, calibrated synchrotron light, single electrons in traps and rings, protons and ions, aligned crystals, lasers and plasmas, colliding beams, pulsars and radiative corrections; the complete list is in `data/search_log.json`, and the 149 sources opened or tried are in `code/sources.csv`.
A measurement enters the main list if (i) a free charge is accelerated by a field that is given independently of the radiation; (ii) radiated energy, power, spectrum with its height, energy loss or damping was observed; (iii) \(\chi\) can be computed within a factor of 2; (iv) a measured and a predicted number exist or can be worked out; and (v) the source is open and was read. If a source prints several settings, all are entered. Two kinds of entry are listed for context although they do not meet all five conditions: the 11 fitted ones, where the field or another input was adjusted to the radiation, so that (i) is not fully met, and the 9 without a number, which fail (iv). They never count as a test.

#### The table.

It has 106 entries. Of these 92 are in the main list: 44 absolute, 28 relative, 11 fitted, 9 without a number. The other 14 are shown but not counted, because they test something else: polarisation of stored beams, emission suppressed by a metal wall, damping changed by a cavity or by other processes, or detection without a prediction. Several numbers were read off published figures by a program; a second reading by another method agreed within 1.9% for the spectra used here, except 6.5% for one curve partly covered by others. The germanium points were read once; their errors are 4% and more.

# 3. The map

![Figure 1. The absolute tests we found end at \(\chi=1.9\times10^{-6}\); most of the uses at higher \(\chi\) rest on relative tests or on none. \(\chi\) as quoted by the sources. Below: relative error of every entry of the main list. Open symbols and crosses, in the grey band at the top, have no stated error. Horizontal lines run from the mean to the highest \(\chi\). Lighter band: 10 to 30%. Above: where the formulas are used, with a mark for each design or model. Off the scale to the left: protons in the SPS (\(\chi=2.3\times10^{-14}\)) and HERA (\(2.0\times10^{-14}\), [20]), and a trapped electron plasma (\(4\times10^{-12}\)), all without a stated error. Roman numerals: regions of Table 1.](figures/map.png)

|  | \(\chi\) | \(G\) | absolute tests | other tests | in use |
| --- | --- | --- | --- | --- | --- |
| I | below 0.0017 | above 0.99 | 38 entries, 5 places, \(\chi=1.6\times10^{-7}\) to \(1.9\times10^{-6}\); best error 1.2% | LEP, one electron in IOTA (fitted) | storage rings; collisions in circular colliders\(^{\mathrm a}\) |
| II | 0.0017–0.019 | 0.99–0.90 | none | silicon (relative) | pulsar models |
| III | 0.019–0.20 | 0.90–0.50 | none | diamond, germanium, E-144 (relative); lasers (fitted) | pulsar models; ILC to 500 GeV |
| IV | 0.20–1 | 0.50–0.18 | none | germanium, tungsten (relative); laser (fitted) | ILC 1 TeV\(^{\mathrm b}\) |
| V | 1–10 | 0.18–0.019 | none | tungsten, silicon (relative) | CLIC and three others |
| VI | above 10 | below 0.019 | none | none | seven advanced designs |

{0.97\textwidth}
\(^{\mathrm a}\) CEPC and FCC-ee at the top-quark energy [37, 38], \(\chi\) of \(4.7\times10^{-4}\) and \(7.4\times10^{-4}\), above all absolute tests. The quantum correction is only 0.25 to 0.40% there, below the precision of any test, so little depends on this gap. \(^{\mathrm b}\) One design by mean \(\chi\), so not “in use” by our rule; every CLIC bunch also passes through this region.

**Table 1.** *What is tested in each region, and what is used there, in the sources we could read. \(G\): quantum over classical power. “No absolute test” says nothing about whether the formula is right.*

Figure 1 and Table 1 show the result. *Every absolute test with a stated error lies between \(\chi=1.6\times10^{-7}\) and \(1.9\times10^{-6}\)* (demonstrated, for the sources we surveyed). The highest acceleration among them is \(4.3\times10^{23} \mathrm{m/s^2}\). The quantum correction there is one part in \(10^5\); these tests say nothing about quantum effects.

# 4. Weak fields: the whole loss confirmed to ten per cent, X-rays to three, with one exception

\setlength{\tabcolsep}{4.5pt}

| place | measured | \(\chi\) | \(n\) | \(R\) | error |
| --- | --- | --- | --- | --- | --- |
| SURF II, NIST [10] | light at 210–300 nm | \(1.6\times10^{-7}\) | 3 | 0.99–1.02 | 0.01–0.03 |
| ALS, Berkeley [8] | heat of filtered X-rays | \(6.8\times10^{-7}\) to \(1.1\times10^{-6}\) | 3 | 0.99–1.02 | 0.03 |
| ALBA, Barcelona [11] | energy loss per turn | \(1.9\times10^{-6}\) | 1 | 1.04 | 0.10 |
| SLAC damping ring [17, 15] | damping, vertical | \(9.7\times10^{-7}\) to \(1.0\times10^{-6}\) | 5 | 0.85–0.98 | 0.03–0.07 |
| the same | damping, other directions | \(9.7\times10^{-7}\) to \(1.0\times10^{-6}\) | 6 | 0.95–1.06 | 0.04–0.09 |
| the same, tune changed [15] | damping, vertical | \(9.7\times10^{-7}\) | 6 | 0.88–1.01 | 0.01–0.03 |
| the same, tune changed | damping, horizontal\(^{\mathrm a}\) | \(9.7\times10^{-7}\) | 6 | 0.41–1.03 | 0.02–0.06 |
| ATF, KEK [18] | damping, vertical | \(4.4\times10^{-7}\) | 4 | 0.92–1.02 | 0.02–0.04 |
| the same | damping, other directions | \(4.4\times10^{-7}\) | 4 | 0.84–1.05 | 0.03–0.25 |
| SLAC damping ring [14] | energy loss per turn | \(1.1\times10^{-6}\) | 1 | 1.00 | not given |
| the same, 0.95 GeV | damping\(^{\mathrm b}\) | \(6.6\times10^{-7}\) | 2 | 0.96–1.54 | not given |
| ALS, Berkeley [12] | energy loss per turn | \(6.6\times10^{-7}\) | 1 | 1.02 | not given |
| SPS, protons [19] | energy loss per turn\(^{\mathrm c}\) | \(2.3\times10^{-14}\) | 1 | 0.96 | not given |
| trapped electron plasma [23] | cooling time\(^{\mathrm d}\) | \(4.0\times10^{-12}\) | 1 | 0.70 | not given |

{0.97\textwidth}
\(^{\mathrm a}\) The horizontal time lengthens strongly when the tune is changed (Figure 2). One of the seven settings is the usual one; it is counted in the first two lines for this ring. \(^{\mathrm b}\) No error printed. The text of the source calls both damping times lower than predicted, but the horizontal one is printed as longer (6.7 against 6.4 ms); copied as printed. \(^{\mathrm c}\) Our evaluation: loss at 270 minus loss at 120 GeV\(/c\). The two gas pressures give 51.6 and 44.5 meV per turn. \(^{\mathrm d}\) The authors state agreement within 30%.

**Table 2.** *Absolute tests. \(R\): measured over predicted power; for several values the range is given, with the smallest and largest error. Entries without an error are no tests by our rule.*

#### The whole loss.

One measurement with an error covers the energy radiated at all wavelengths. At ALBA the loss per turn was measured from the bunch spiralling inwards without accelerating voltage [11], at the highest \(\chi\) of all, \(1.9\times10^{-6}\): \(R=1.04\pm0.10\). The drift of the bunch is turned into an energy with the calculated momentum compaction factor of the ring, which says how much the orbit shortens with energy. *The classical total power holds there within 10%* (holds up). Two further rings agree more closely (94 against 92 keV and 84.0 against 84.4 keV, Table 2), but print no error.

#### The X-ray part.

At the Advanced Light Source the heat of the light was measured with a block of metal [8], at \(\chi\) up to \(1.1\times10^{-6}\): \(R=1.001\pm0.03\). The block did not see all the light. It stood behind 0.254 mm of beryllium, in most runs also behind aluminium or plastic. From the printed powers, 42% of the radiated power reached it at 1.9 GeV and 19% at 1.5 GeV, and only 2.4% behind the thickest filter. We sent the classical spectrum through beryllium and aluminium ourselves, with the absorption tables of NIST [9], and met the nine printed predictions we compared within 0.15%.\(^\dagger\) Without added filters, 90% of the heat comes from photons of 2.9 to 13.6 keV at 1.9 GeV.
This is an absolute test of the power in X-rays (holds up). It is no test of the whole power: more or less light at the absorbed wavelengths would leave the heat unchanged.

The 3% is the authors' estimate for the heat alone, rounded up from 2.3%: mass, specific heat, current and slope of the temperature. It does not contain the prediction. With the older absorption tables \(R\) falls from 1.001 to 0.969, a shift as large as the quoted error. The magnetic field has no printed error; 1% more field would mean 1.9 to 4.3% more heat, depending on filter and energy.
A first comparison had failed by 8 to 24% at 1.9 GeV. The agreement came after three inputs were replaced: beam energy, magnetic field and absorption tables. The new values came from others and were not fitted to the heat, so we keep the entry as absolute.

#### Light at one wavelength.

The light of a small ring at NIST (\(\chi=1.6\times10^{-7}\)) was compared at 210 to 300 nm with three kinds of calibrated lamps [10]. At 250 nm the three ratios combine to \(0.994\pm0.013\) (holds up); the ring's own 1% is common to them and was counted once. This tests the height of the calculated spectrum in a narrow band far below its peak.

#### If the spectrum has its calculated shape.

The three results can be combined only on an assumption: that a wrong formula would shift all of them by one common factor, with the shape of the spectrum, the transmission of the filters and the geometry as calculated. Heat and loss per turn then give for this factor

\[ R_{\text{common}}=1.004\pm0.029, \]

of which the heat carries 92% of the weight. With the older absorption tables it is 0.974, lower by one standard deviation. The quoted error does not contain this choice. With the light at 250 nm added the factor is \(0.996\pm0.012\); the light then carries 82% of the weight. These numbers fit the assumption (indicated). They do not measure the total power to 3% or to 1%. Without the assumption the only direct test of the whole power is ALBA, to 10%.

The first tests at synchrotrons in the 1950s reported agreement too [22]; the original papers are closed, and we found no error margins for them.

#### LEP.

The loss at LEP is often quoted as confirmed to parts in \(10^4\). What was confirmed so well is its dependence on energy. The bending radius carries a correction factor \(0.9970\pm0.0005\) that was fitted to the same data and attributed to the ends of the magnets [13]. A height of the power wrong by 0.3% would be absorbed by it. We therefore list LEP as fitted.

#### Damping.

In a ring, the radiated energy is replaced by the accelerating field, and this damps the oscillations of the particles. How the damping is shared between the directions follows from the theory of the ring, so a damping time is less direct than a measured energy. Damping is the back-reaction itself: without it, approximation (1) predicts none. Ten horizontal and longitudinal damping times at the usual settings give \(0.993\pm0.016\). The nine vertical ones, however, give

\[ R_{\text{vertical}}=0.927\pm0.013, \]

with the error enlarged to account for their scatter. In both rings, at SLAC [17, 15] and at KEK [18], the vertical motion dies out more slowly than calculated. Two of the nine values fail by our rule, each by 4.4 standard deviations: \(R=0.854\) (SLAC, 1995) and \(R=0.916\) (KEK).

![Figure 2. Damping times in the SLAC ring do not measure the radiated power reliably. The horizontal damping time changes by a factor of 2.5 when only the tune of the ring, a setting of the focusing magnets, is changed. Energy and bending field, and with them the radiated power, stay the same. Dashed line: calculated time (vertical and horizontal nearly equal). Data: [15], Table 2.](figures/tune.png)

#### Is the formula to blame?

We think not, for two reasons, and a third that is conditional.\(^\dagger\) They were found after the deviation had been seen, and this should be borne in mind.

1. In the SLAC ring the horizontal time went from 3.74 to 9.31 ms, against a calculated 3.84 ms, when only the tune was changed (Figure 2). Five of these seven horizontal values and one vertical value fail by our rule as well, so that in total eight entries fail.
2. The loss per turn measured directly in the same ring was 84.0 keV, against 84.4 keV calculated [14]; no error is printed. The slow vertical damping of 1995 would need 72 keV.
3. The heat of the X-rays, measured in another ring at the same \(\chi\), agrees within 3%. This speaks against a power 7% too low only if the spectrum has its calculated shape. The loss per turn at ALBA is free of this condition, but with its error of 10% it cannot exclude 7%.

For their data of 1992 the accelerator physicists give a cause of their own. Limberg et al. found that the soft edges of the short magnets reduce the calculated loss by 13%, and attribute a remaining difference of about 10% to a shift of the orbit by misaligned magnet supports [16]. This was not measured independently. Their loss, scaled to 1.21 GeV, is 84.5 keV, in agreement with the 84.4 keV above.

None of this proves the cause. The sum of horizontal and vertical damping rates, which depends almost only on the power, is also low: \(0.958\pm0.011\).\(^\dagger\) A beam energy 1.4% below nominal would explain it, and the SLAC authors mention a possible change of momentum of 1%; but this is not shown. The two failures at usual settings also disappear if the printed errors are 1.5 times too small, or if the ring carries a common error of 5%. Our statement is therefore: *the limit is exceeded, the cause is not known, and the damping data alone would allow a power 4% too low* (indicated). The one direct measurement of the whole loss with an error does not exclude this either.

# 5. Strong fields: the quantum formula does better, on a relative scale

![Figure 3. One case in detail: electrons of 80 GeV in a diamond 1.5 mm thick, mean \(\chi=0.058\). Only the two calculations with quantum loss follow the data. Without loss of energy along the path the radiation is overestimated. With the classical loss the electron is slowed too much and then radiates too little at high photon energy. Below: calculated over measured, up to 42 GeV, where the errors stay small; grey band: measurement error. Data and curves read off Fig. 3 of [24] and redrawn.](figures/diamond.png)

#### One case.

Aligned rows of atoms in a crystal act on a fast electron like a strong, extended field. Figure 3 shows the spectrum that the NA63 collaboration at CERN measured with 80 GeV electrons in diamond [24, 25]. We summed data and curves over the photon energy, which gives the radiated energy. The measured sum is 0.984 of the calculation with quantum factor and 0.951 of the one photon by photon, with a statistical error of 0.02. It is 0.597 of the calculation without loss.

Against the curve called “Landau–Lifshitz” it is 1.458, larger than 1, although the classical formula predicts *more* radiation. The reason is that this curve is mixed: the electron loses energy classically, but the light is calculated with quantum theory. To compare with a fully classical picture we simulated the path ourselves.\(^\dagger\) The electron would then lose 71% of its energy; with quantum factor 55%. The measured value corresponds to about 49%, that is 0.70 of the classical and 0.89 of the quantum prediction.
This 49% is inferred, not read off: it is the loss in the authors' own calculation times the measured ratio, on the assumption that the apparatus sees the same share of the light in the data as in the simulation. The spectra contain only electrons that entered the diamond within 35 \(\mu\)rad of the axis, and for silicon (2021) positrons within 30 \(\mu\)rad of the crystal planes [24]. The area under the plotted data is only 28.5% of the beam energy, because data and curves are shown as the apparatus sees them. The plotted curves contain 58% (diamond) and 31% (silicon, 2021) of the energy that the authors' table gives for the same calculation. The source states a detection efficiency of about 3/4 for unaligned crystals; we could not reproduce the lower shares from the published information. If the simulated apparatus is wrong, the ratios and the inferred losses are wrong with it.

![Figure 4. In strong crystal fields the classical formula predicts far too much radiation; the quantum one stays near 1, but not always within the errors. Left: absolute tests. Entries of one ring have the same \(\chi\) and are spread sideways for clarity; grey: tune changed, see Figure 2. Right: crystals, over \(\chi_P\), the mean weighted with the radiated power (Section 2). Circles: quantum calculation. Filled squares: classical with energy loss, our calculation for the same field distribution and threshold. Open triangles: classical without loss. Open diamonds: quantum light without loss of energy along the path (diamond, silicon). Pale: the lead-glass detector. For visibility the circles are shifted to the right by 3%, the open triangles to the left by 3%, the lead-glass points to the right by a further 7%. Bars: printed error and, for the classical values, that of our calculation. The reading error (up to 1.9%, Section 2) is not drawn but enters the counts. Two germanium entries at 10 GeV with errors above 60% are not drawn.](figures/ratio.png)

#### Three questions.

The crystals can answer three different questions, and each needs its own prediction (Figure 4 and Table 3). Does the classical formula fail? Does the electron lose energy along the way? Does the quantum calculation fit? We count a comparison as a miss if it differs by more than three standard deviations. The error contains the printed one and that of our reading. The counts describe single points; several points come from the same crystal and are not independent.

#### Classical formula (germanium, tungsten).

The sources print only quantum calculations. We therefore calculated the classical prediction under the same conditions:\(^\dagger\) the same field as a function of the distance from the row of atoms, electrons spread evenly over it, the same thickness and photon threshold. Nothing was adjusted. The classical value of \(R\) is the measured value divided by the printed quantum curve times the ratio of our classical to our quantum result. The reference, ordinary bremsstrahlung in the unaligned crystal, drops out of this ratio. It matters only in the check that follows, where we take the full ordinary bremsstrahlung of the stated thickness, without a threshold. As a check, our quantum calculation agrees with the printed one within 1.5% for tungsten [29]; for germanium [28] at 20 GeV and above the ratio is 0.89 to 1.24, and we enter this difference as an error.

For tungsten the classical formula without energy loss predicts 9 to 40 times the radiation observed (\(R\) from 0.11 down to 0.025). Most of this is impossible: the electron would radiate more than its whole energy. With the loss included, \(R\) is 0.44 to 0.52. This is the fair comparison, and here the classical formula is wrong by a factor of about 2. The quantum calculation gives 0.90 to 1.07; at a nominal \(\chi=3.0\) it is \(1.001\pm0.051\). The tungsten data of Kirsebom et al. are known to us only through Baier and Katkov [29]. In all, the classical formula with loss misses 13 of 17 comparisons, namely all of tungsten and all of germanium at 50 GeV and above, with \(\chi_P\) from 0.32 to 6.1 and \(R\) between 0.22 and 0.52. Without loss it misses 14.

The classical spectrum contains photons with more energy than the electron has. If these are left out by hand, \(R\) for tungsten lies between 0.74 and 1.64. The height is then about right, but the dependence on energy is wrong (\(\chi^2_{\text{fit}}=75\) for five points and a free height), and 11 of 17 comparisons are still missed. Such a cut is itself a piece of quantum theory. The germanium paper also shows a spectrum for which the classical shape is clearly inadequate [][Fig. 12]{na63_2012}.

#### Energy loss (diamond, silicon).

For these crystals the authors printed a calculation with quantum light but without loss of energy along the path. It is a test of the back-reaction, not of the classical formula. All six comparisons of the summed energy miss it, but none does if the height is uncertain by 15%. So the evidence has to come from what does not depend on the height.

*Diamond, shape of the spectrum.*\(^\dagger\) We gave each calculation in Figure 3 its own free height and compared only the shape, between 2 and 42 GeV, the range of the lower panel. Without loss of energy \(\chi^2\) is 346 for 21 degrees of freedom; photon by photon it is 20. With a further independent error of 5% on every point the values are 203 and 14. This is a single run, so neither the height nor a change between runs enters. It does assume that the simulated response of the apparatus has the right dependence on photon energy. Over the whole range no calculation fits (517 and 174 for 35), but the order is the same. *The electrons do lose energy as they radiate* (holds up).

*Silicon, positrons, thin against thick.*\(^\dagger\) The thicker the crystal, the more the loss counts, and the summed energies follow this. If all runs with the same beam divergence share one free height, the calculation without loss fails (\(\chi^2_{\text{fit}}=57\) for three points at 85 \(\mu\)rad and 77 for two at 100 \(\mu\)rad), while the one with loss fits much better (1.3 and 4.4). This holds for one shared height only. The runs were not alike: the mean angle of entry was 27, 62 and 7 \(\mu\)rad for the crystals of 1.1, 4.2 and 6.2 mm at 85 \(\mu\)rad, and 70 and 50 \(\mu\)rad for those of 2.0 and 6.2 mm at 100 \(\mu\)rad [][Table I]{na63_2019}. The authors put these angles into the simulation, but they give no error for the response from run to run. If it varied independently by 5% of the value, \(\chi^2_{\text{fit}}\) without loss would drop to 6.1 and 6.3, which no longer decides. The calculation without loss is excluded at three standard deviations as long as this error stays below 3.4% and 4.1%.
The shape of the single spectra points the same way: with a free height for each, the calculation with loss has the smaller \(\chi^2\) in all five. But neither fits within the printed errors (at best 197 for 43 degrees of freedom). *Silicon supports the loss of energy, on the condition that the relative response of the runs is known to about 3%* (indicated).

#### Quantum calculation.

It does not pass everywhere. Of 23 comparisons it misses nine: four with the lead-glass detector and all five silicon spectra of 2019. The lead glass gives 0.64 to 0.75 at 50 GeV and above, where the other detector in the same beam gives 0.87 to 1.19; the authors blame photons that arrive together. Part of the deficit may lie in the calculation: the printed germanium curve is a formula for constant electron energy, and by our calculation the loss of energy lowers it by 9 to 24%.\(^\dagger\) With this correction two of the four lead-glass points would still miss, while all points of the other detector stay within two standard deviations. We keep the printed curve in the counts. For diamond the deviation is 2.9 standard deviations with the printed error alone and 2.0 with the reading error, so it is no miss.

The silicon spectra [26] lie at 0.813 to 0.932. This is no reading error: our second reading agrees within 1.3%. The pattern is telling.\(^\dagger\) With the beam of 85 \(\mu\)rad divergence the three crystals of 1.1, 4.2 and 6.2 mm give \(0.813\) to \(0.831\), practically the same deficit, although the energy loss changes the prediction by 5% in the thinnest and 21% in the thickest. With the beam of 100 \(\mu\)rad the deficit is smaller: 0.932 for 2.0 mm and 0.891 for 6.2 mm. There the thicker crystal lies lower, by about two standard deviations with the reading errors and three without, so a small effect of the thickness is not excluded. A wrong radiation reaction should grow with thickness; a deficit that goes with the beam points to the apparatus (indicated). In a later paper the collaboration describes the two beams: the one of 85 \(\mu\)rad was slightly tilted against the line of the detectors, so that fewer particles reached the last ones, and simulating the experiment is difficult for the full beam, where data and simulation generally differ more than for particles selected by angle [25]. Whether this explains the whole deficit is not shown.

#### How much rests on the errors.

The printed errors of the crystal data are statistical in the papers we could read. The error of the height is not given. We therefore added a common error to all.\(^\dagger\) With 15%, the classical formula with loss still misses 13 of 17, and the quantum calculation none of 23 (one, if the 15% are taken of the prediction and scaled with the measured value). With 10% the quantum calculation misses one. With 30%, the classical formula with loss is no longer excluded by any single point.

The points of one experiment share their height, so we also tested them together, with one common factor for each data set. Tungsten needs a factor of \(1.007\pm0.031\) for the quantum calculation and \(0.489\pm0.016\) for the classical one with loss. We state the fit as a tail area: the probability of a \(\chi^2\) at least as large, if the errors are normal and the points independent except for one common error of the height. With a common error of 15% this is, for the classical formula with loss, 0.014 for tungsten and \(1.4\times10^{-4}\) for the better germanium detector; with 30% it is 0.34 for tungsten. So the classical formula could be saved only by heights that are wrong by a factor of 2.0 in one experiment and 3.5 in the other, while the quantum calculation needs \(0.92\pm0.05\) for germanium. *The classical formula fails in the cases measured at \(\chi_P\) of 0.32 to 6.1, and the quantum one fits much better* (holds up). Below that the only direct comparisons, germanium at 10 and 20 GeV, are too imprecise to decide. The summed energy does not separate approximations (3) and (4) in any crystal; the best, diamond, reaches 1.9 standard deviations. The shape of the diamond spectrum prefers photon by photon (\(\chi^2\) of 20 against 75, with 5% per point added 14 against 43, for 21 degrees of freedom)\(^\dagger\) (indicated).

#### The background of the germanium data.

Here the height rests on a subtraction. Without the crystal the detector still saw \(1/1.125=89%\) of the signal of the unaligned crystal. This was measured once, at 120 GeV, and used at all energies [28]. After the subtraction the crystal seemed to radiate as if it had 0.46% of a radiation length instead of the expected 0.87%. The authors suspect extra material in the beam line, which would weaken the light of the aligned and of the unaligned crystal by the same fraction and drop out of their ratio. Both steps are assumptions, and the first has a long lever: if the background share \(b\) is wrong, the measured excess over 1 changes by the factor \((1-0.889)/(1-b)\).
We varied \(b\) for the pair spectrometer.\(^\dagger\) One percentage point up or down moves the common height of the quantum calculation from 0.92 to 1.00 or 0.85. Each percentage point in the background thus counts 7 to 9% in the height. For the classical formula with loss the common height would be 1 only at a share of 97%; the crystal itself would then have supplied 3% of the unaligned signal, not 11%. For any share within four points of the measured one, the classical formula misses the same four of six energies. *The germanium result against the classical formula therefore survives an error of several points in the background; the agreement with the quantum calculation is only as good as this subtraction* (holds up, on the condition that the share is the same at all energies within these limits).

#### Lasers.

Electrons shot at intense laser pulses reach \(\chi\) of 0.07 to 0.3 [30, 31, 32, 33]. They show that the electrons lose energy, and two of the experiments prefer a quantum description. But the laser strength at the point of collision was inferred from the same electrons or rests on an assumed delay. These are fitted comparisons. In Poder et al. the shift of the electron peak is 0.57 of the Landau–Lifshitz prediction and 0.80 of the one with quantum factor [31]; the measured peak has no printed error. SLAC experiment E-144 was normalised to ordinary scattering in the same shots and gives \(1.12\pm0.34\) for infrared light [34]. The laser was too weak there for \(G\) to apply. From the running experiment E-320 we found talks and an abstract, but no paper.

#### Collisions at SLAC.

The only colliding beams with a measured loss are those of the SLC, at a mean \(\chi\) of 0.0016. A report states agreement “to about 20%” with 49 MeV calculated, but gives no measured number [35]. The paper with the measurement could not be opened. According to its abstract the beam sizes and bunch lengths were fitted to the measured loss, so it would count as fitted.

# 6. Where the formulas are used

#### Storage rings.

Rings are designed with the classical power [21]. Of the storage rings in our table, all but the two highest lie at or below the highest absolute test. LEP 2 lay a factor 1.9 above it, with its height fitted. FCC-ee at 175 GeV has \(\chi=4.0\times10^{-6}\) [36]. This is the same decade as the highest absolute test but a factor 2.2 above it, so it is not covered directly. In particle energy it is a factor 59 above, and in the laboratory ratio of radiation to bending force a factor 127.\(^\dagger\) That the test at low energy carries over is a consequence of theory: the power in a constant field depends on \(\chi\) alone. We have no reason to doubt it here, but it is a step. LEP tested the dependence on energy up to 104.5 GeV, with the height fitted.

#### Protons.

The losses of the proton rings SPS and HERA are calculated with the same formula at \(\chi\) near \(2\times10^{-14}\). The one measurement, in the SPS, gives \(R=0.961\) without a stated error [19]. By our rule the use is untested. If the spread of its two readings (7.1%) is taken as the error, it is tested.\(^\dagger\) We do not make much of this gap.

#### Colliding beams.

When two dense bunches cross, each particle is bent by the field of the other bunch. The designs use the quantum formula, photon by photon in simulation codes. Mean values of \(\chi\) are 0.062 for ILC at 500 GeV [37], 3.34 for CLIC at 3 TeV, with peaks up to 10.9 [39], and 1 to 22,466 for ten plasma and other advanced designs [40]. CLIC lies a factor of \(1.8\times10^{6}\) above the highest absolute test. For \(\chi\) up to 5 the crystals give a relative test, and the quantum formula passes it in tungsten. A crystal is not a bunch, so this is a transfer.
*Above \(\chi=10\) there are seven designs and we found no measurement of any kind* (demonstrated, for the sources we surveyed). Theory itself expects new effects at very large \(\chi\) [2].

#### Pulsars.

Models of pulsar light use the classical force or the classical formula for curved paths [41, 42, 43, 44, 45]. Where radiation balances the electric field at the surface of the star, their own formulas give \(\chi=0.015\) for a millisecond pulsar, 0.034 for a young one and 0.108 for a magnetar. Quantum theory predicts 8, 16 and 36% less power there, from the exact integral for a constant field. For particles above the polar cap \(\chi\) is 0.0023, and the correction is 1.4%.
These are upper ends; further out the fields are weaker. The authors know the issue: Pétri states that quantum effects become noticeable when the ratio of photon to particle energy, \(1.5 \chi\), approaches 1, and checks that it stays below about 1 [42]. Our point is that the correction reaches a third already at \(\chi=0.1\). What do the crystals say about this? No crystal datum tests the classical power directly at these \(\chi\) with useful precision. If the loss is inferred as in Section 5, the radiated energy is 0.76 (silicon, mean \(\chi=0.012\)) and 0.70 (diamond, 0.058) of our classical calculation (indicated). This goes in the direction quantum theory predicts, but it depends on the simulated apparatus. Nor is a crystal a pulsar: the field varies over far shorter lengths. The correction therefore rests on theory, supported but not proven by crystals. How much this changes the light of a pulsar we did not calculate.

#### Particle scattering.

Radiative corrections in scattering experiments have no place on this map. They are computed as a sum over photon emission between incoming and outgoing particles, order by order in \(\alpha\) [46]. There is no external field and no path, so no acceleration can be stated, and we do not invent a \(\chi\). They have been tested in their own variables. At Mainz the tail of electron–proton scattering was described “to a few parts per thousand” over 200 MeV, with the overall height set to 1 [47].
BaBar compared a second hard photon with two simulation programs: at small angle the ratio is \(0.763\pm0.019\) for one, while the sum of additional photons is \(1.061\pm0.015\) for the other [48]. The first is a misfit of one program's approximation, not of quantum electrodynamics.

# 7. The conditions fixed in advance

*Condition 1 for the standard account: wherever a formula is in use, an absolute test agrees with it.* Met for electron storage rings, not met for colliding beams and pulsars. For the whole power in the rings it rests on ALBA and, through the theory of the ring, on the damping times.

*Condition 2: where the classical formula fails, the quantum one agrees.* Met only in part. Of the 13 comparisons that exclude the classical formula with loss, four also miss the quantum calculation, all of them with the lead-glass detector. For the silicon spectra, which miss the quantum calculation too, no classical one is available.

*Condition 1 for the objection: a formula is in use without an absolute test.* Met. Five cases lie above region I, where no absolute test exists at all: colliding beams in regions III, V and VI, and pulsars in II and III. Two more lie inside region I and exist only because we judge that region decade by decade: collisions in circular colliders near \(\chi=10^{-4}\) and proton rings near \(10^{-14}\). If region I is taken as one piece, these two disappear and the five remain.

*Condition 2 for the objection: a formula in use fails an absolute test.* Met by the letter, by the damping times. For the reasons in Section 4 we do not count it against the formula.

#### How stable is this?

We varied the rules in ten ways fixed in advance and 33 added ones.\(^\dagger\) Leaving out any one of the five places closes none of the seven gaps and opens no new one. Without ALBA the highest absolute test would drop from \(\chi=1.9\times10^{-6}\) to \(1.1\times10^{-6}\). The gaps also stay the same if LEP is counted as absolute, or if the heat behind filters and the light at 250 nm are left out as covering only part of the spectrum. The gap above \(\chi=10\) is present in all ten fixed variations. The others depend on one decision: whether a comparison with a reference sample counts. If it does, colliding beams in III and V and pulsars in II and III become “tested”. For colliding beams the test is passed, in tungsten. For pulsars it does not help: there the crystals were compared with quantum calculations, not with the classical formula in use.
*Regions II to V must therefore be called “not absolutely tested”, never simply “untested”.*

We expected, and wrote down, a few tests at the level of some per cent to tens of per cent around \(\chi\) of 0.1 to 1. The tests are there, but none is absolute.

# 8. What this does not show

- **A gap is no evidence against a formula.** The quantum formula follows from quantum electrodynamics, which is tested very precisely elsewhere. We ask only what has been measured for strongly accelerated charges.
- **Energy is not motion.** That the radiated energy agrees does not show that the motion of a radiating charge is understood. The equation of Lorentz, Abraham and Dirac has solutions that accelerate without a force; removing them makes the charge react before the force begins. The Landau–Lifshitz equation avoids both by assuming that the radiation force is small in the rest frame. We describe this difficulty but do not count it as a failed measurement. Of the entries in classes A and B, only the damping times, at \(\chi\) of \(4\times10^{-7}\) to \(1.0\times10^{-6}\), measure the motion with a stated error.
- **Part of the spectrum is not all of it.** The most precise energy measurements saw X-rays behind filters or light at one wavelength. The energy at all wavelengths is tested with a stated error at one place only, to 10%.
- **Closed sources.** Two crystal experiments and one laser experiment at \(\chi\) of 0.3 to 7 are not open. If one of them contained an absolute height with an error of 10%, region IV or V would be tested. We assume nothing about it.
- **Absolute is a matter of degree.** Two of the five places, the heat measurement and the SLAC ring, compared again with improved inputs after a first disagreement. The inputs were measured, not fitted.
- **Our own calculations are partial.** Our crystal simulation reproduces 19 of 20 published energy losses within 15%, 14 of them within 5%. One does not fit: diamond, 1 mm, 40 GeV, printed as 20%, ours 32%. It does not fit its neighbours in the same table either and is probably a misprint. The classical prediction for germanium and tungsten treats the field as constant while a photon is formed and the electrons as evenly spread at every depth, as the sources do. If each electron kept its distance from the row of atoms, the printed quantum curve would not be met (0.35 to 0.46 of it), so the even spread is supported. We did not reproduce the spectra of diamond and silicon, nor the loss in colliding beams, which our simple estimate without mutual focusing meets only roughly; no result rests on it.
- **Read only once.** The silicon spectra of 2018 [27] have no error bars. They are in the table but decide nothing.

# 9. Conclusion

The whole power radiated by accelerated charges has been tested absolutely to 10%, at \(\chi=1.9\times10^{-6}\), an acceleration of \(4.3\times10^{23} \mathrm{m/s^2}\) (holds up). Parts of the spectrum have been tested better: X-rays behind filters to 3%, at \(\chi\) near \(10^{-6}\), and light at one wavelength to 1.3%, at a still lower \(\chi\). Only if the shape of the spectrum is as calculated does this carry over to the whole. Up to \(\chi=5\) there are relative tests. They exclude the classical formula with energy loss in the cases measured, germanium from 50 GeV and tungsten from 35 GeV, by a factor of 2 and more, unless the heights of two experiments are wrong by such factors (holds up). These cases lie at \(\chi_P\) (weighted with the power) of 0.32 to 6.1; the lowest is \(\chi=0.24\) as the source quotes it, so a limit such as 0.3 depends on the convention. That electrons lose energy along the path follows from the shape of one diamond spectrum. Tungsten meets the quantum formula within 10%; silicon lies 7 to 19% below it, in a way that goes mainly with the beam and not with the thickness. Above \(\chi=10\) we found nothing. Four measurements would change this map most: the loss per turn in a storage ring with an error of 1%; a crystal experiment at \(\chi\) of 0.1 to 1 with a calibrated height and a stated systematic error; the beam energy loss in collisions with independently measured bunches; and a damping time with a measured orbit in one ring where the loss per turn is also measured with an error.

# Appendix A. The crystal comparisons

\setlength{\tabcolsep}{5pt}

|  |  |  |  |  | classical | quantum light, |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| crystal and beam | \(\chi\) | \(\chi_P\) | quantum | \(\sigma\) | with loss | no loss | no loss |
| germanium, pair spectrometer [28] |  |  |  |  |  |  |  |
| 10 GeV | 0.048 | 0.071 | \(44\pm62\) | \(+0.7\) | \(7\pm13\) | \(6\pm11\) | – |
| 20 GeV | 0.096 | 0.14 | \(1.98\pm0.82\) | \(+1.2\) | \(0.85\pm0.41\) | \(0.72\pm0.34\) | – |
| 50 GeV | 0.24 | 0.32 | \(1.19\pm0.27\) | \(+0.7\) | \(0.22\pm0.05\) | \(0.15\pm0.04\) | – |
| 100 GeV | 0.48 | 0.60 | \(1.04\pm0.11\) | \(+0.4\) | \(0.32\pm0.04\) | \(0.19\pm0.02\) | – |
| 120 GeV | 0.58 | 0.71 | \(0.87\pm0.06\) | \(-2.2\) | \(0.28\pm0.03\) | \(0.15\pm0.02\) | – |
| 150 GeV | 0.72 | 0.86 | \(0.90\pm0.13\) | \(-0.7\) | \(0.29\pm0.06\) | \(0.15\pm0.03\) | – |
| \addlinespace[2pt] germanium, lead glass |  |  |  |  |  |  |  |
| 10 GeV | 0.048 | 0.071 | \(3.8\pm2.4\) | \(+1.1\) | \(1.29\pm0.84\) | \(1.13\pm0.74\) | – |
| 20 GeV | 0.096 | 0.14 | \(1.27\pm0.25\) | \(+1.1\) | \(0.65\pm0.14\) | \(0.55\pm0.12\) | – |
| 50 GeV | 0.24 | 0.32 | \(0.71\pm0.06\) | \(-5.1\) | \(0.34\pm0.07\) | \(0.26\pm0.05\) | – |
| 100 GeV | 0.48 | 0.60 | \(0.75\pm0.05\) | \(-4.9\) | \(0.31\pm0.06\) | \(0.19\pm0.03\) | – |
| 120 GeV | 0.58 | 0.71 | \(0.64\pm0.02\) | \(-14.4\) | \(0.26\pm0.04\) | \(0.15\pm0.02\) | – |
| 150 GeV | 0.72 | 0.86 | \(0.68\pm0.09\) | \(-3.5\) | \(0.26\pm0.04\) | \(0.14\pm0.02\) | – |
| \addlinespace[2pt] tungsten [29] |  |  |  |  |  |  |  |
| 35 GeV | 0.70 | 1.14 | \(0.92\pm0.08\) | \(-1.1\) | \(0.45\pm0.04\) | \(0.113\pm0.010\) | – |
| 70 GeV | 1.40 | 2.09 | \(0.90\pm0.14\) | \(-0.7\) | \(0.44\pm0.07\) | \(0.063\pm0.010\) | – |
| 110 GeV | 2.20 | 3.08 | \(1.07\pm0.08\) | \(+0.9\) | \(0.52\pm0.04\) | \(0.050\pm0.004\) | – |
| 149 GeV | 2.98 | 4.00 | \(1.00\pm0.05\) | \(+0.0\) | \(0.48\pm0.03\) | \(0.036\pm0.002\) | – |
| 243 GeV | 4.86 | 6.09 | \(1.06\pm0.06\) | \(+1.0\) | \(0.51\pm0.03\) | \(0.025\pm0.002\) | – |
| \addlinespace[2pt] diamond, 1.5 mm [24] |  |  |  |  |  |  |  |
| 80 GeV | 0.058 | 0.21 | \(0.95\pm0.02\) | \(-2.0\) | – | – | \(0.597\pm0.010\) |
| \addlinespace[2pt] silicon, positrons of 50 GeV [26] |  |  |  |  |  |  |  |
| 6.2 mm, 100 \(\mu\)rad | 0.014 | 0.026 | \(0.891\pm0.010\) | \(-7.6\) | – | – | \(0.712\pm0.008\) |
| 2.0 mm, 100 \(\mu\)rad | 0.015 | 0.029 | \(0.932\pm0.008\) | \(-5.2\) | – | – | \(0.857\pm0.007\) |
| 6.2 mm, 85 \(\mu\)rad | 0.014 | 0.026 | \(0.814\pm0.008\) | \(-15.4\) | – | – | \(0.642\pm0.006\) |
| 4.2 mm, 85 \(\mu\)rad | 0.014 | 0.028 | \(0.831\pm0.008\) | \(-13.8\) | – | – | \(0.699\pm0.007\) |
| 1.1 mm, 85 \(\mu\)rad | 0.015 | 0.030 | \(0.813\pm0.013\) | \(-11.9\) | – | – | \(0.775\pm0.012\) |

**Table 3.** *Which calculation fits which crystal. Measured over calculated radiated energy, relative to an unaligned sample. \(\chi\): as quoted by the source (see Section 2); \(\chi_P\): mean weighted with the radiated power, our calculation; at the energy of entry for germanium and tungsten, along the path for diamond and silicon. \(\sigma\): deviation of the quantum calculation from 1 in standard deviations, with printed and reading error; the errors after \(\pm\) do not contain the reading error. Quantum: photon by photon where published, otherwise with factor \(G\). The classical columns are our own calculation and contain its error; dashes: no such calculation. The germanium values at 10 and 20 GeV have large errors: only photons above 2 or 3 GeV were counted, which leaves little signal.*

# Appendix B. Sources that matter and were not read

None of these could be retrieved: they are not openly accessible, or the server refused the file. Each is marked. No number in this paper rests on them; where an abstract is mentioned, only the abstract was read.

- Kirsebom et al. 2001, tungsten crystal, 35 to 243 GeV (\(\chi\) about 0.7 to 7); [doi:\nolinkurl{10.1103/PhysRevLett.87.054801}](https://doi.org/10.1103/PhysRevLett.87.054801). [not retrieved]
- Belkacem et al. 1985 to 1988, germanium crystal (\(\chi\) about 0.3 to 1); CERN-EP/85-18; [doi:\nolinkurl{10.1016/0370-2693(86)91059-2}](https://doi.org/10.1016/0370-2693(86)91059-2); [doi:\nolinkurl{10.1016/0370-2693(88)91630-9}](https://doi.org/10.1016/0370-2693(88)91630-9). [not retrieved]
- CoReLS 2024, laser on multi-GeV electrons (\(\chi\) 0.4 to 0.5 (abstract)); [doi:\nolinkurl{10.1038/s41566-024-01550-8}](https://doi.org/10.1038/s41566-024-01550-8). [not retrieved]
- Bonvicini et al. 1989, SLC beams; the open copy contains another paper from page 3 on (\(\chi\) of order 0.001); [doi:\nolinkurl{10.1103/PhysRevLett.62.2381}](https://doi.org/10.1103/PhysRevLett.62.2381). [not retrieved]
- Shaw, Arp, Lykke 2006, SURF III, 0.5% agreement with the Schwinger formula (abstract only); [doi:\nolinkurl{10.1103/PhysRevSTAB.9.070701}](https://doi.org/10.1103/PhysRevSTAB.9.070701). [not retrieved]
- Arp et al. 2000 and Shirley et al. 2018, SURF III; [doi:\nolinkurl{10.1088/0026-1394/37/5/2}](https://doi.org/10.1088/0026-1394/37/5/2); [doi:\nolinkurl{10.1063/1.5018412}](https://doi.org/10.1063/1.5018412). [not retrieved]
- Metrology Light Source against a cryogenic radiometer, Metrologia 48, 219 (2011); [doi:\nolinkurl{10.1088/0026-1394/48/3/017}](https://doi.org/10.1088/0026-1394/48/3/017). [not retrieved]
- Applied Optics 25, 2409 (1986), BESSY within 0.3% (abstract only); [doi:\nolinkurl{10.1364/AO.25.002409}](https://doi.org/10.1364/AO.25.002409). [not retrieved]
- Foukal and Jauniskis, SURF II low by about 9% against a radiometer; known only through [10]; no identifier found. [not retrieved]
- Rivkin, thesis, Caltech 1986, SLC damping ring (server refused); no identifier found. [not retrieved]
- Corson 1953, Phys. Rev. 90, 748: energy loss per turn at 205 to 280 MeV, “excellent agreement” with classical theory (abstract only); [doi:\nolinkurl{10.1103/PhysRev.90.748}](https://doi.org/10.1103/PhysRev.90.748). [not retrieved]
- Raimondi et al. 1997, SLAC-REPRINT-2011-015: energy loss of both beams in SLC collisions; beam sizes and bunch lengths were fitted to it (abstract only); by our rule a fitted comparison (SLC collisions, \(\chi\) of order 0.001); SLAC-REPRINT-2011-015. [not retrieved]
- Jpn. J. Appl. Phys. 25, 130 (1986): absolute intensity of soft X-rays, ETL storage ring (abstract only); [doi:\nolinkurl{10.1143/JJAP.25.130}](https://doi.org/10.1143/JJAP.25.130). [not retrieved]

# Data and code availability

The table of measurements with source and page for every entry, the list of all sources with address, the code and the results are at https://github.com/Calculemus1685/t007-radiation-strong-acceleration. The sources are not copied; a script fetches them and a log holds date, size and SHA-256 of each file. `METHOD.md` contains the rules fixed in advance, `DISCREPANCIES.md` the corrections made on the way, `OBJECTIONS.md` the strongest objections and our answers. All sources were retrieved on 30 December 2026, the absorption tables of NIST on 31 December; the versions of the arXiv papers are listed in `data/arxiv_versions.json`.
A program compares every computed number in this paper with the results. Used: Python 3.12.13, numpy 2.5.2, scipy 1.18.0, mpmath 1.4.1, matplotlib 3.11.1.

#### Who did what.

Claude Opus 5.6, the language model named on the title page, searched and read the sources, fixed the rules, wrote and ran the programs, read the figures and wrote the text. No measurement was made for this paper. The automated review named on the title page covered two earlier versions, both dated 30 December 2026; the second had 17 pages, and the changes made in answer to it are part of this version. The replies to both reviews are in `report/REPLY.md`.

# Closing note

Results in science are never final. The findings reported here depend on the data,
methods and sources available at the date of this paper. Further investigation,
independent repetition and criticism are welcome.

# References

1. T. G. Blackburn, Radiation reaction in electron-beam interactions with high-intensity lasers (2020), [arXiv:1910.13377](https://arxiv.org/abs/1910.13377).
2. A. Fedotov et al., Advances in QED with intense background fields (2022), [arXiv:2203.00019](https://arxiv.org/abs/2203.00019).
3. G. Sarri et al., Input to the European Strategy for Particle Physics: strong-field quantum electrodynamics (2025), [arXiv:2504.02608](https://arxiv.org/abs/2504.02608).
4. J. Esberg, U. I. Uggerh{\o}j, Does experiment show that beamstrahlung theory – strong field QED – can be trusted?, J. Phys.: Conf. Ser. 198, 012007 (2009), [doi:10.1088/1742-6596/198/1/012007](https://doi.org/10.1088/1742-6596/198/1/012007).
5. A. Gonoskov et al., Charged particle motion and radiation in strong electromagnetic fields (2021), [arXiv:2107.02161](https://arxiv.org/abs/2107.02161).
6. A. Kropf, I. Schulthess, Primer of strong-field quantum electrodynamics for experimentalists (2026), [arXiv:2511.10315](https://arxiv.org/abs/2511.10315).
7. T. G. Blackburn, Theory uncertainties in predictions of strong-field QED (2025), [arXiv:2508.03975](https://arxiv.org/abs/2508.03975).
8. M. E. Malinowski, A. Ting, Total X-ray power measurements in the Sandia LIGA program, Sandia National Laboratories report SAND2005-4725 (2005), [doi:10.2172/876323](https://doi.org/10.2172/876323), open copy: [OSTI 876323](https://www.osti.gov/servlets/purl/876323).
9. J. H. Hubbell, S. M. Seltzer, Tables of X-ray mass attenuation coefficients and mass energy-absorption coefficients, NIST Standard Reference Database 126, [doi:10.18434/T4D01F](https://doi.org/10.18434/T4D01F), tables for beryllium and aluminium: [physics.nist.gov](https://physics.nist.gov/PhysRefData/XrayMassCoef/tab3.html).
10. A. Thompson, E. A. Early, T. R. O'Brian, Ultraviolet spectral irradiance scale comparison: 210 nm to 300 nm, J. Res. Natl. Inst. Stand. Technol. 103, 1 (1998), [doi:10.6028/jres.103.001](https://doi.org/10.6028/jres.103.001), open copy: [nvlpubs.nist.gov](https://nvlpubs.nist.gov/nistpubs/jres/103/1/j31tho.pdf).
11. A. A. Nosych, B. Bravo, U. Iriso, Energy loss measurements with streak camera at ALBA, IBIC 2018, [doi:10.18429/JACoW-IBIC2018-THOB02](https://doi.org/10.18429/JACoW-IBIC2018-THOB02).
12. J. M. Byrd, S. De Santis, A novel method for measuring energy loss in electron rings, Proc. PAC 2001, [doi:10.1109/pac.2001.987373](https://doi.org/10.1109/pac.2001.987373), open copy: [WPAH111](https://jacow.org/p01/papers/WPAH111.pdf).
13. LEP Energy Working Group, Calibration of centre-of-mass energies at LEP 2 for a precise measurement of the W boson mass (2004), [arXiv:hep-ex/0410026](https://arxiv.org/abs/hep-ex/0410026).
14. L. Rivkin et al., Accelerator physics measurements at the damping ring, SLAC-PUB-3690 (1985), [INSPIRE copy](https://s3.cern.ch/inspire-prod-files-a/a3517dac03781281f88dcb5ae9c5b736).
15. F. J. Decker et al., Measured emittance versus store time in the SLC damping ring, Proc. EPAC 1992, p. 342, [EPAC1992_0342](https://accelconf.web.cern.ch/e92/PDF/EPAC1992_0342.PDF).
16. T. Limberg et al., Calculations of emittance and damping time effects in the SLC damping rings, Proc. EPAC 1992, p. 682, [EPAC1992_0682](https://accelconf.web.cern.ch/e92/PDF/EPAC1992_0682.PDF).
17. C. Simopoulos, R. L. Holtzapple, Damping rate measurements in the SLC damping rings, Proc. PAC 1995, [doi:10.1109/pac.1995.505788](https://doi.org/10.1109/pac.1995.505788), open copy: [WAC04](https://epaper.kek.jp/p95/ARTICLES/WAC/WAC04.PDF).
18. T. Naito et al., Damping wiggler study at KEK-ATF, Proc. PAC 2005, [doi:10.1109/pac.2005.1591277](https://doi.org/10.1109/pac.2005.1591277), open copy: [MPPE044](https://accelconf.web.cern.ch/p05/PAPERS/MPPE044.PDF).
19. J. Arnold et al., Energy loss of proton and lead beams in the CERN-SPS, Proc. PAC 1997, p. 1813, [doi:10.1109/pac.1997.751026](https://doi.org/10.1109/pac.1997.751026), open copy: [4V036](https://epaper.kek.jp/pac97/papers/pdf/4V036.PDF).
20. W. Kriens, U. Hurdelbrink, H. Burkhardt, An energy loss measurement at HERA-p, Proc. EPAC 2002, [MOPLE036](https://epaper.kek.jp/e02/PAPERS/MOPLE036.pdf).
21. M. Sands, The physics of electron storage rings, SLAC-121 (1970), [doi:10.2172/1453884](https://doi.org/10.2172/1453884), open copy: [digital.library.unt.edu](https://digital.library.unt.edu/ark:/67531/metadc865991/).
22. I. M. Ternov, Synchrotron radiation, Physics-Uspekhi 38, 409 (1995), [doi:10.1070/pu1995v038n04abeh000082](https://doi.org/10.1070/pu1995v038n04abeh000082), open copy: [ufn.ru](https://ufn.ru/ufn95/ufn95_4/ufn954c.pdf).
23. B. R. Beck, J. Fajans, J. H. Malmberg, Temperature and anisotropic-temperature relaxation measurements in cold, pure-electron plasmas (1996), [doi:10.1063/1.871749](https://doi.org/10.1063/1.871749), open copy: [nnp.ucsd.edu](https://nnp.ucsd.edu/pdf_files/PP3_1250_96.pdf).
24. C. F. Nielsen et al. (NA63), Experimental verification of the Landau–Lifshitz equation, New J. Phys. 23, 085001 (2021), [doi:10.1088/1367-2630/ac1554](https://doi.org/10.1088/1367-2630/ac1554).
25. C. F. Nielsen et al. (NA63), Radiation reaction near the classical limit in aligned crystals (2020), [arXiv:2008.10411](https://arxiv.org/abs/2008.10411).
26. T. N. Wistisen et al., Quantum radiation reaction in aligned crystals beyond the local constant field approximation (2019), [arXiv:1906.09144](https://arxiv.org/abs/1906.09144).
27. T. N. Wistisen et al., Experimental evidence of quantum radiation reaction in aligned crystals (2017), [arXiv:1704.01080](https://arxiv.org/abs/1704.01080).
28. K. K. Andersen et al. (NA63), Experimental investigations of synchrotron radiation at the onset of the quantum regime (2012), [arXiv:1206.6577](https://arxiv.org/abs/1206.6577).
29. V. N. Baier, V. M. Katkov, Coherent and incoherent processes and the LPM effect in oriented single crystals at high-energy (2006), [arXiv:hep-ph/0607235](https://arxiv.org/abs/hep-ph/0607235).
30. J. M. Cole et al., Experimental evidence of radiation reaction in the collision of a high-intensity laser pulse with a laser-wakefield accelerated electron beam (2017), [arXiv:1707.06821](https://arxiv.org/abs/1707.06821).
31. K. Poder et al., Experimental signatures of the quantum nature of radiation reaction in the field of an ultra-intense laser (2018), [arXiv:1709.01861](https://arxiv.org/abs/1709.01861).
32. E. E. Los et al., Observation of quantum effects on radiation reaction in strong fields (2026), [arXiv:2407.12071](https://arxiv.org/abs/2407.12071).
33. A. Matheron et al., Compton photons at the GeV scale from self-aligned collisions with a plasma mirror (2024), [arXiv:2412.19337](https://arxiv.org/abs/2412.19337).
34. C. Bamber et al., Studies of nonlinear QED in collisions of 46.6 GeV electrons with intense laser pulses, SLAC-PUB-8063 (1999), [doi:10.2172/10011](https://doi.org/10.2172/10011), open copy: [slac.stanford.edu](https://www.slac.stanford.edu/pubs/slacpubs/8000/slac-pub-8063.pdf).
35. P. C. Rowson, M. Woods, Experimental issues for precision electroweak physics at a high-luminosity Z factory (2000), [arXiv:hep-ex/0012055](https://arxiv.org/abs/hep-ex/0012055).
36. K. Oide et al., Design of beam optics for the Future Circular Collider e\(^+\)e\(^-\) collider rings (2016), [arXiv:1610.07170](https://arxiv.org/abs/1610.07170).
37. Q. Xiu et al., Study of the beamstrahlung effects at the CEPC (2015), [arXiv:1505.01270](https://arxiv.org/abs/1505.01270).
38. M. Boscolo, A. Ciarma, Characterisation of the beamstrahlung radiation at FCC-ee (2023), [arXiv:2307.15597](https://arxiv.org/abs/2307.15597).
39. A. Hartin, A closer look at the beam-beam processes at ILC and CLIC (2012), [arXiv:1203.0045](https://arxiv.org/abs/1203.0045).
40. T. Barklow et al., Beam delivery and beamstrahlung considerations for ultra-high energy linear colliders (2023), [arXiv:2305.00573](https://arxiv.org/abs/2305.00573).
41. B. Cerutti, A. A. Philippov, A. Spitkovsky, Modelling high-energy pulsar light curves from first principles (2016), [arXiv:1511.01785](https://arxiv.org/abs/1511.01785).
42. J. Pétri, Pulsar gamma-ray emission in the radiation reaction regime (2019), [arXiv:1901.11439](https://arxiv.org/abs/1901.11439).
43. J. Pétri, Particle acceleration and radiation reaction in a strongly magnetized rotating dipole (2022), [arXiv:2207.00624](https://arxiv.org/abs/2207.00624).
44. I. Tomczak, J. Pétri, Particle motion in ultra-strong electromagnetic fields of neutron stars: the influence of radiation reaction (2023), [arXiv:2306.11482](https://arxiv.org/abs/2306.11482).
45. A. N. Timokhin, A. K. Harding, On the polar cap cascade pair multiplicity of young pulsars (2015), [arXiv:1504.02194](https://arxiv.org/abs/1504.02194).
46. A. Afanasev et al., Radiative corrections: from medium to high energy experiments (2023), [arXiv:2306.14578](https://arxiv.org/abs/2306.14578).
47. M. Mihovilovič et al., First measurement of proton's charge form factor at very low \(Q^2\) with initial state radiation (2016), [arXiv:1612.06707](https://arxiv.org/abs/1612.06707).
48. J. P. Lees et al. (BaBar), Measurement of additional radiation in the initial-state-radiation processes e\(^+\)e\(^-\to\mu^+\mu^-\gamma\) and e\(^+\)e\(^-\to\pi^+\pi^-\gamma\) at BABAR (2023), [arXiv:2308.05233](https://arxiv.org/abs/2308.05233).
