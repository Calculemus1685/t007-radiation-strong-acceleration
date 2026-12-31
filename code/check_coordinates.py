"""Compare the computed coordinates with numbers printed in the papers.

Each line: what, computed, printed, allowed relative difference, source and page. The allowed
difference is the rounding of the printed number or the stated accuracy of the comparison; where
it is wider, the reason is given. Writes results/coordinate_checks.json; ends with an error if a
check fails.   Usage: python code/check_coordinates.py
"""
import json, math
from pathlib import Path

from scipy import constants as C

from build_table import CGAMMA, ME, MP, MU, RE, coordinates
from coordinates import M, chi_field, chi_ring, crit_E

ROOT = Path(__file__).resolve().parents[1]
c, e, hbar, me = C.c, C.e, C.hbar, float(M["electron"])
entries = {x["id"]: x for x in json.loads((ROOT / "data" / "measurements.json").read_text())["entries"]}
co = lambda i: coordinates(entries[i])
checks = []


def check(what, computed, printed, tol, source, note="", known=None):
    d = float(computed) / printed - 1
    checks.append({"what": what, "computed": float(computed), "printed": printed, "difference": d, "allowed": tol, "ok": abs(d) <= tol, "source": source, "note": note, "known_difference": known})


def loss(gamma, rho, Z=1):
    """Energy loss per turn in eV: (4 pi/3) Z^2 (e^2/4 pi eps0) beta^3 gamma^4 / rho, for a ring of
    equal, sharply bounded magnets. e^2/4 pi eps0 = r_e m_e c^2 is the same for all particles."""
    beta = math.sqrt(1 - 1 / gamma**2)
    return 4 * math.pi / 3 * Z**2 * RE * ME * 1e9 * beta**3 * gamma**4 / rho


def crit_energy(chi, E_GeV):
    """Critical photon energy in eV = (3/2) chi E."""
    return 1.5 * float(chi) * E_GeV * 1e9


# 1. particle energies and chi
for pz, g in ((14, 14.96), (120, 127.9), (270, 287.8)):
    check(f"gamma of protons at {pz} GeV/c", math.hypot(pz / MP, 1), g, .001, "sps_ions_pac97, Table 2, p. 1815")
check("gamma of lead ions (charge 82, mass 208) at 270 GeV/c per charge", 270 * 82 / (208 * MU), 113.4, .005, "sps_ions_pac97, Table 2, p. 1815", "mass taken as 208 atomic mass units", known="DISCREPANCIES D5")
check("the same with 208 proton masses", 270 * 82 / (208 * MP), 113.4, .001, "sps_ions_pac97, Table 2, p. 1815", "reproduces the printed number")
check("critical electric field, V/cm", crit_E(M["electron"]) / 100, 1.32e16, .004, "na63_2012, p. 1")
check("critical magnetic field, T", crit_E(M["electron"]) / C.c, 4.414e9, .0002, "na63_2012, p. 1")
check("chi_s at 10 GeV from chi_s = 0.723 at 150 GeV", co("ge_pairs_10GeV")["chi"], .048, .011, "na63_2012, p. 5")
check("critical photon energy = 1.5 chi E, MLS at 630 MeV and 1.38 T, eV", crit_energy(chi_field(.630 / ME, 1.38 * c, me), .630), 364, .005, "mls_insp, Table I")
check("critical photon energy, BESSY II, keV", crit_energy(co("bessy2_light")["chi"], 1.7186) / 1e3, 2.5, .025, "bessy2_talk2004, p. 8")
check("critical wavelength, SLC damping ring, nm", 2 * math.pi * hbar * c / e / crit_energy(chi_ring(1.19 / ME, 2.04, me), 1.19) * 1e9, .68, .01, "damping_slc_pac95, p. 1")
# 2. energy loss per turn and damping
check("loss per turn, SLC damping ring, keV", loss(1.21 / ME, 2.037) / 1e3, 84.4, .02, "damping_slc_pub3690, p. 1", "energy is printed to three digits: 0.4% there is 1.6% here", known="DISCREPANCIES D6")
r = co("als_loss_2001")
check("loss per turn, ALS at 1.5 GeV, keV", loss(r["gamma"], r["bending_radius_m"]) / 1e3, 92, .05, "loss_als_pac2001, p. 2345", "radius from the field at a beamline of the same ring")
check("loss per turn, APS accumulator ring, keV", loss(co("aps_par_loss_2020")["gamma"], co("aps_par_loss_2020")["bending_radius_m"]) / 1e3, 1.72, .01, "loss_aps_ibic2020, p. 68")
check("loss per turn, LEP at 100 GeV, GeV", loss(100 / ME, 3026) / 1e9, 2.9, .02, "lep2_energy, p. 3")
check("field of the LEP dipoles at 100 GeV, gauss", 100e9 / c / 3026 * 1e4, 1070, .035, "lep2_energy, p. 3", "the 3026 m are an effective radius: 2% of the bending is elsewhere")
for pz, u in ((120, 2.2), (270, 55.8)):
    check(f"loss per turn, SPS protons at {pz} GeV/c, meV", loss(math.hypot(pz / MP, 1), 741.3) * 1e3, u, .025, "sps_ions_pac97, Table 2, p. 1815", "printed with one decimal")
for i, u in (("rhic_gold_70", 4.95), ("rhic_gold_100", 20.6)):
    k = entries[i]["conditions"]
    check(f"loss per turn, RHIC gold, gamma {k['gamma']}, eV", loss(k["gamma"], k["rho_m"], 79), u, .01, "suppression_epac08, Table 1, p. 2520", "radius from another paper, rhic_pac97, p. 1")
U = CGAMMA * 1.3**4 / 5.73
check("vertical damping time, ATF, ms", 2 * 1.3 * 138.6 / c / U * 1e3, 28.5, .06, "damping_atf2005, p. 2810; 138.6 m: atf_ring_apac98", "bending only; the magnets of this ring also focus, which changes the field along the path")
U = CGAMMA * 1.19**4 / 2.037
check("vertical damping time, SLC, ms", 2 * 1.19 * 35.27 / c / U * 1e3, 3.56, .03, "damping_slc_pac95, p. 3", known="DISCREPANCIES D6")
for E, t, src in ((1.19, 3.56, "damping_slc_pac95, p. 3"), (1.153, 3.88, "damping_slc_epac92, Table 1, p. 343"), (1.21, 3.45, "damping_slc_pub3690, p. 1")):
    check(f"the same from the printed loss of 84.4 keV at 1.21 GeV instead of the radius, {E} GeV, ms", 2 * E * 1e9 * 35.27 / c / (84.4e3 * (E / 1.21)**4) * 1e3, t, .025, src)
U = CGAMMA * 1.153**4 / 2.037
check("vertical damping time, SLC at 1.153 GeV, ms", 2 * 1.153 * 35.27 / c / U * 1e3, 3.88, .03, "damping_slc_epac92, Table 1, p. 343", known="DISCREPANCIES D6")
g = 1.15 / ME
check("polarisation time, Duke ring, min", 1 / (5 * math.sqrt(3) / 8 * RE * hbar * g**5 / (me * 2.10**3) * (2.10 / 17.10)) / 60, 62, .02, "esrf_pol (Duke paper), p. 1")
# 3. slow electrons
k = entries["project8_2015"]["conditions"]
g = 1 + k["T_keV"] * 1e-6 / ME
w = e * k["B_T"] / me
P = lambda T: 2 / 3 * RE * me * c * (e * k["B_T"] / me)**2 * ((1 + T * 1e-6 / ME)**2 - 1)
check("power of a 30 keV electron at 0.9467 T, fW", P(30) * 1e15, 1.74, .02, "project8_2015, p. 4")
chi = coordinates(entries["project8_2015"])["chi"]
check("the same power from chi: (2/3) alpha (m c^2)^2/hbar chi^2, 30.4 keV, against the direct formula", 2 / 3 * C.alpha * (me * c**2)**2 / hbar * chi**2, P(30.4), 1e-6, "own formula, no printed number")
B = 6.13e4
check("cooling time of the plasma, 9 m c^3/(8 e^2 Omega^2), s", 9 * c / (8 * RE * (e * 6.13 / me)**2), 4e8 / B**2, .04, "plasma_cooling_beck1996, Eq. 3, p. 1252", "printed as 4e8/B^2, one digit")
check("lifetime of the cyclotron motion in free space at 150 GHz, ms", 3 * c / (4 * RE * (2 * math.pi * 150e9)**2) * 1e3, 90, .02, "penning_hanneke2011, p. 6")
# 4. lasers, crystals, colliding beams
check("chi, Cole et al.", co("cole_2018")["chi"], .07, .08, "cole2018, p. 4", "one digit printed")
check("highest chi, Poder et al.", co("poder_2018_LL")["chi_max"], .25, .06, "poder2018, pp. 2, 5", "'up to 25%', energies 'exceeding 2 GeV'")
check("chi, plasma mirror, Apollon", co("plasma_mirror_apollon")["chi"], .15, .04, "plasma_mirror2024, p. 4")
check("chi, plasma mirror, ELI-NP", co("plasma_mirror_eli")["chi"], .3, .04, "plasma_mirror2024, p. 4")
check("chi, Los et al., at focus, single energy 609 MeV", co("los_2026")["chi_max"], .13, .25, "los2026, p. 6", "printed as 'at most 0.13 +- 0.02', a mean over the beam; computed for the peak of the pulse")
g = 46.6 / ME
for wl, a in ((1.053, .4), (.527, .3)):
    ph = 2 * math.pi * hbar * c / (wl * 1e-6) / (me * c**2)
    EL = a * math.sqrt(2) * 2 * math.pi * me * c**2 / (e * wl * 1e-6)      # peak field, linear polarisation, V/m
    if a == .3:
        check("E144: peak laser field in the electron's rest frame, V/cm", EL * g * (1 + math.cos(math.radians(17))) / 100, 5e15, .1, "e144_bamber1999, p. 6", "one digit printed; a0 there is a root mean square")
check("NA63: alpha gamma chi for 13 GeV and chi = 0.15", C.alpha * 13 / ME * .15, 29, .05, "na63_verif2021, p. 4", "chi printed as 'about 0.15'")
s = coordinates(entries["slc_beamstrahlung"])["beam_size_m"]
check("SLC beam width, micrometre", s[0] * 1e6, 1.5, .05, "slc_disruption, p. 1")
check("SLC beam height, micrometre", s[1] * 1e6, .65, .09, "slc_disruption, p. 1", "other running period")
for n, E, N, sx, sy, sz, u in (("LEP2", 104.5, 58e10, 270e-6, 3.5e-6, 16e-3, .25e-4), ("CEPC", 120, 37.1e10, 73.7e-6, .16e-6, 2.26e-3, 4.7e-4),
                              ("ILC 250 GeV", 125, 2e10, 729e-9, 7.7e-9, 300e-6, 200e-4), ("ILC 500 GeV", 250, 2e10, 474e-9, 5.9e-9, 300e-6, 620e-4)):
    check(f"mean chi in colliding beams, {n}", 5 / 6 * N * RE**2 * E / ME / (C.alpha * (sx + sy) * sz), u, .03, "cepc_beamstr, Table 1, p. 2")

# 5. readings from figures
fig = json.loads((ROOT / "results" / "figure_readings.json").read_text())
rows = fig["na63_2012"]["readings"][0]["rows"]
x2 = sum(((q["value"] - q["theory"]) / (q["error_down"] if q["value"] > q["theory"] and not q["error_down_cut_by_axis"] else q["error_up"]))**2 for q in rows)
check("chi-square of the six points read off, germanium, pair spectrometer", x2, 7.99, .02, "na63_2012, p. 7", "tests reading of values, error bars and curve")
for a, b in zip(fig["tungsten_second_hand"]["readings"][0]["rows"], fig["tungsten_second_reading"]["readings"][0]["rows"]):
    for k in ("value", "error", "theory"):
        check(f"tungsten, {round(a['x'])} GeV, {k}: first against second figure", a[k], b[k], .01, "baier_2006 Fig. 2a, beamstr_trust2009 Fig. 3")

if __name__ == "__main__":
    (ROOT / "results" / "coordinate_checks.json").write_text(json.dumps(checks, indent=1) + "\n")
    for q in checks:
        print(f"{'ok   ' if q['ok'] else 'KNOWN' if q['known_difference'] else 'BAD  '} {q['what'][:78]:78s} {q['computed']:.4g}  {q['printed']:.4g}  {100*q['difference']:+.1f}%  (allowed {100*q['allowed']:.1f}%)")
    bad = [q for q in checks if not q["ok"] and not q["known_difference"]]
    known = [q for q in checks if not q["ok"] and q["known_difference"]]
    print(len(checks), "checks,", len(known), "differ and are described in DISCREPANCIES.md,", len(bad), "unexplained")
    raise SystemExit(1 if bad else 0)
