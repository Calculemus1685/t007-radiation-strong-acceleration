# METHOD: T007, where the radiation of strongly accelerated charges has been tested

Written 2026-12-30, phase 1, and frozen. Later changes go to `DISCREPANCIES.md`, never here.

**What was known when this was written.** The sources in `code/sources.csv` had been searched and their main numbers seen. The limits below are
therefore not blind. No value measured/predicted had been computed, no table of measurements existed, and the ranges of use had been read only for some colliders.

**Prior work.** Maps of this field exist and are to be credited: Blackburn 2020 (arXiv:1910.13377, Fig. 2: a0 against chi, laser experiments and two crystal experiments),
Fedotov et al. 2022 (arXiv:2203.00019, Fig. 2), arXiv:2504.02608 (Fig. 2). They show where experiments were done. None of them shows how precise a test was, whether it was absolute, any
storage ring, trap or proton beam, or where the formulas are used. Esberg and Uggerhoj 2009 (J. Phys. Conf. Ser. 198, 012007) ask our question for colliding beams alone and answer it with yes.
What remains is a map with precision, normalisation and ranges of use. No such map was found.

## 1. Coordinates

For a particle of mass m, charge Ze, energy gamma m c^2, speed beta c:

- **chi** = force in the rest frame over m^2 c^3/hbar = hbar a/(m c^3), a the proper acceleration. For a transverse field: gamma E/E_c, E_c = m^2 c^3/(Z e hbar)
  (1.323e18 V/m for the electron; 4.41e9 T). For a circular orbit: beta^2 gamma^2 (hbar/mc)/rho. **Always with the particle's own mass**, for protons and ions too.
  The accelerator literature writes Upsilon for it.
- **a = chi m c^3/hbar**: 2.33e29 m/s^2 times chi for the electron, 4.27e32 m/s^2 times chi for the proton.
- **Energy** gamma, and gamma m c^2.
- **Radiation force over applied force**, two numbers that must not be mixed up:
  - eta_lab = (2/3) Z^2 alpha gamma chi/beta, in the laboratory. It says how strongly the motion is damped. NA63 uses alpha gamma chi, without 2/3.
  - eta_rest = (2/3) Z^2 alpha chi, in the rest frame. It says whether the Landau-Lifshitz step (radiation force small against applied force) is allowed. It is 0.0049 at chi = 1 for an electron.
- **Share of energy lost** in one passage, and per damping time in a ring where that applies.
- For lasers and undulators also a0 (transverse momentum over m c). Below a0 of about 1 the field is not constant while a photon is formed, and G below does not apply.

**Which chi is plotted:** the mean over the particles and the field, weighted with the radiated power if the source allows it; a bar runs to the highest chi reached. If a source gives only the peak, the symbol is marked "peak".

**Quantum factor** G(chi) = radiated power, quantum over classical, in a constant field: the integral of Blackburn, eq. 20, computed by `code/coordinates.py`. The common fit formula agrees with it within 1.3% at the nine values checked.
G = 0.99 at chi 0.0017, 0.9 at 0.019, 0.7 at 0.080, 0.5 at 0.20, 0.18 at 1, 0.019 at 10.

**Regions**, set by G:

| Region | chi | Meaning |
|---|---|---|
| I | below 0.0017 | classical and quantum power differ by less than 1% |
| II | 0.0017 to 0.019 | 1 to 10% |
| III | 0.019 to 0.2 | 10 to 50% |
| IV | 0.2 to 1 | 50 to 82% |
| V | 1 to 10 | quantum factor below 0.18 |
| VI | above 10 | quantum factor below 0.02 |

Region I spans many decades; it is reported decade by decade.

## 2. Which measurements are included

A measurement enters the **main table** if all five hold:

1. A free charge is accelerated by a field that is given independently of the radiation, along a path that can be stated.
2. Observed is the radiated energy or power, the photon spectrum with its height, the energy lost by the charge, or the damping of its motion.
3. The source gives enough to compute chi within a factor of 2.
4. The source gives a measured and a predicted number, or a prediction can be computed from the conditions stated in it.
5. The source can be opened without a subscription and was read. A figure may be read off, twice and independently, with the reading error added.

**Second list, shown but not counted:** detections without a number; polarisation by synchrotron radiation (Sokolov-Ternov: it tests the spin part, not the radiated energy); numbers of photon *absorption* or pair creation; damping changed by a cavity or waveguide.
**Closed list:** sources that matter and could not be opened. No number rests on them. If an open paper shows their data, that paper is the source and the entry is marked "second hand".
Proposals, simulations and talks without a paper are named, never counted.
Tests that disagreed are searched for as carefully as those that agreed, and enter by the same rule.

## 3. What a comparison rests on

| Class | Meaning |
|---|---|
| **A, absolute** | every quantity in the prediction was measured without using the radiation under test |
| **B, relative** | the height is set by another process or by a reference sample (for example bremsstrahlung in amorphous material) |
| **C, fitted** | at least one quantity was adjusted that can imitate a change of the radiated power (energy, laser strength, bending radius, overall height) |
| **D, no number** | agreement stated without a number that can be checked |

- Every B entry names the reference and its error; every C entry names the fitted quantity and says what remains tested (for example, the dependence on energy).
- One experiment may have two entries, for example C for the height and A for the shape.
- A fitted quantity that agrees with an independent measurement counts as A, with the error of that independent measurement.
- Agreement of a formula with the experiment's own simulation is not a measurement.

**Independence.** Entries share a group if they share the apparatus and the analysis code, or the normalisation. Regions are judged by the number of groups, not of entries.

## 4. Measured over predicted

R = measured/predicted, for each of four approximations: (1) classical power without back-reaction; (2) classical with the Landau-Lifshitz force; (3) with G(chi), energy lost continuously; (4) fully stochastic (photon by photon).

- (1) and (3) are computed by us wherever the source gives the conditions; (2) for a given field by integrating the energy loss; (4) is quoted. Every R says "computed" or "quoted".
- Error of R: measurement, prediction and conditions (field, energy, geometry) in quadrature. If a source gives no error, R is listed without one and cannot count as a test.
- If the energy loss changes R by less than a tenth of its error, (1) and (2) are given as one.
- **A test tells two approximations apart** if their R differ by more than 2 standard deviations.
- What was observed is recorded beside R: energy (power, spectrum, loss) or motion (damping, deflection). The two are never merged.

**Precision grades, by the error of R:** precise up to 1%; good up to 10%; rough up to 30%; above that, an indication only.

**Limit for failure:** |R - 1| above 3 standard deviations **and** above 2%. Between 2 and 3: tension, reported. The 2% keep a small forgotten correction from being called a failure of theory; a deviation above 3 standard deviations but below 2% is reported by name.
Before a failure is claimed, conventions, factors, units and the conditions are checked, in the order given in the workspace rules. If the source itself says that its conditions differ from those of the formula
(cavity, waveguide, loss of phase), the entry goes to the second list with that reason.

## 5. Gaps

For each region (decade by decade in region I) one of four grades:

- **tested**: at least one class A entry with an error up to 10%, or two independent groups of class A with up to 30%;
- **tested once, roughly**: one class A entry with an error between 10 and 30%;
- **relative or fitted only**: entries of class B or C, none of class A with an error up to 30%;
- **empty**: nothing readable. If the closed list contains an entry there, the grade is **not decidable from open sources**, not "empty".

A region counts for an approximation only if a test there can tell it from its simpler neighbour. An agreement at chi = 0.001 says nothing about G.
The gaps are also shown along gamma and eta_lab. The claim that the power depends on chi alone, so that a test at one energy holds at another, is itself an assumption (constant field while a photon is formed) and is stated as such.

## 6. Ranges of use

At least: storage-ring design; beams colliding at planned colliders; pulsars and other astrophysical models; radiative corrections in particle scattering.
Each range needs a primary source that applies a named formula and gives chi or what is needed to compute it. **Regular use** means: at least two independent published designs, codes or models use it.

**When has a process a chi at all?** Only if (a) the field is given from outside and not changed by the single emission, (b) the charge follows a path, so that an acceleration can be stated, and (c) the field varies little while a photon is formed (a0 above 1, or the equivalent).
If a source shows that its calculation uses none of the three, for example a sum over photon emission between incoming and outgoing momenta, the process gets no place on the map, and the paper says so. No substitute value of chi is invented.
In that case one other question is asked: has that calculation been tested in its own variables?

A range is **covered** if every region it touches is graded "tested"; **partly covered** if some are; **extrapolated** if none is.

## 7. What counts as what

**Supports the standard account (both):**
- S1: in every region where an approximation is in regular use, at least one class A entry agrees with it within the limit of section 4, with an error up to 30%.
- S2: wherever a test shows that the classical formula fails (more than 3 standard deviations), the quantum one agrees.

**Supports the objection (any one):**
- O1: an approximation in regular use has no class A entry with an error up to 30% in a region it is used in.
- O2: an approximation in regular use fails a class A test by more than the limit of section 4.

**O1 and O2 are different findings and never reported as one.** O1 says that something is untested; it does not say that it is wrong. O2 says that it disagrees with measurement.
If a region is "not decidable from open sources", O1 is **undecided** there. The verdict is given for each approximation and region, not only once for the whole map.

**Expected** (from the brief, stated so that it cannot be claimed later): excellent agreement at small chi, a few tests at some per cent to tens of per cent around chi 0.1 to 1, nothing absolute well above 1.
How precise and how independent the tests are is the actual result.

## 8. Two statements kept apart

"The radiated energy agrees" is one statement. "The equation of motion of a radiating charge is understood" is another. For a given path, classical theory fixes the radiation completely; the difficulty lies in how the radiation acts back on the path.
The Lorentz-Abraham-Dirac equation has solutions that accelerate without a force, and the way of removing them lets the charge react before the force begins. The Landau-Lifshitz equation avoids both by assuming that the radiation force is small in the rest frame.
The paper describes this in one paragraph. It is not counted as a failed measurement. An agreement in energy is not counted as evidence for the equation of motion either: only entries marked "motion" are.
The corpus (`holzweg.txt`) says that no general formula exists for the radiation of a charge with known acceleration. For a given path that is wrong in classical theory; the paper has to say so, and what is right about the remark.

## 9. Variations fixed now

Results of sections 5 to 7 are repeated with: limits of 5 and 20% in place of 10%, and 20 and 50% in place of 30%; peak chi in place of mean chi; class B counted as absolute; second-hand entries left out.
A verdict that changes in one of them is reported as unstable, with the variation named.
