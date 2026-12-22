<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/neutron_diffraction.md">Français</a> · <a href="../../../es/grids/measurements/neutron_diffraction.md">Español</a></p>

# Powder neutron diffraction (fixed wavelength or time of flight)

`neutron_diffraction` · [Back to the measurement grids](README.md)

> Locates light atoms and magnetic order, which X-rays see poorly.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 6 essential, 7 recommended |
| **Sources** | 8, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| N1 | Copley J. R. D., The Fundamentals of Neutron Powder Diffraction, NIST Recommended Practice Guide, NIST Special Publication 960-2, 2001. | reference book | [DOI](https://doi.org/10.6028/NBS.SP.960-2) | not yet |
| N2 | Kisi E. H., Howard C. J., Applications of Neutron Powder Diffraction, Oxford University Press, Oxford, 2008. | reference book | no link | not yet |
| N3 | Sears V. F., Neutron scattering lengths and cross sections, Neutron News 3(3) (1992) 26–37 ; table reprise par le NIST Center for Neutron Research. | reference book | [link](https://www.ncnr.nist.gov/resources/n-lengths/list.html) | not yet |
| N4 | McCusker L. B., Von Dreele R. B., Cox D. E., Louër D., Scardi P., Rietveld refinement guidelines, Journal of Applied Crystallography 32 (1999) 36–50 (Commission on Powder Diffraction de l'IUCr). | recommendation | [DOI](https://doi.org/10.1107/S0021889898009856) | not yet |
| N5 | Rietveld H. M., A profile refinement method for nuclear and magnetic structures, Journal of Applied Crystallography 2 (1969) 65–71. | seminal article | [DOI](https://doi.org/10.1107/S0021889869006558) | not yet |
| N6 | Black D. R., Mendenhall M. H., Henins A., Filliben J., Cline J. P., Certification of SRM 640f line position and line shape standard for powder diffraction, Powder Diffraction (2020). | recommendation | [DOI](https://doi.org/10.1017/S0885715620000366) | not yet |
| N7 | Toby B. H., R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21 (2006) 67–70. | review | [DOI](https://doi.org/10.1154/1.2179804) | not yet |
| N8 | Peterson V. K., Liu Y., Brown C. M., Kepert C. J., Neutron powder diffraction study of D2 sorption in Cu3(1,3,5-benzenetricarboxylate)2, Journal of the American Chemical Society 128 (2006) 15578. | article on the effect of a parameter | [link](https://www.ncnr.nist.gov/instruments/bt1/pdf/bt1_papers_2006NDP%20study.pdf) | not yet |

## Explanation

Thermal neutrons (reactor, fixed wavelength selected by a monochromator, typically 1–2.5 Å) or a pulsed polychromatic spectrum (spallation source, time-of-flight analysis) are scattered by the nuclei of the sample; Bragg reflections obey the same law as for X-rays. The scattering length varies irregularly from one element and isotope to another and does not decrease with angle: the technique locates light atoms (H/D, Li, O, N) next to heavy atoms, distinguishes neighbors in the periodic table and, through the neutron magnetic moment, determines magnetic structures. The analysis is done by Rietveld refinement.

**What the grid covers.** Included: powder neutron diffraction, at fixed wavelength or time of flight, at room, low or high temperature, under adsorbed gas (D2, CO2) or in operando; Rietveld and combined X-ray + neutron refinement. Excluded: neutron total scattering analyzed as a pair distribution function (attached to total_scattering_pdf, whose grid also applies to neutrons), small-angle scattering (SANS), inelastic and quasi-elastic scattering, single-crystal diffraction.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Refinement result: agreement factors, atomic positions, site occupancies, thermal displacement factors, phase fractions** `structure_fit` | % | Rietveld refinement (Rietveld 1969, designed for neutrons) with Sears scattering lengths; the occupancies of light atoms (Li, H/D, O) are the main added value compared with X-rays. The agreement factors depend on the background (high for a hydrogenated sample). | N5, N4, N7 |
| **Lattice parameters** `lattice_parameter` | Å | Refined on the whole pattern; their absolute value depends on calibrating the wavelength or the time-of-flight constants on a standard. | N4, N6 |
| **Phases present** `phase` |  | Identification from nuclear (and magnetic) Bragg reflections; reflections from the container or sample environment must be identified and excluded. | N1 |
| **Bond lengths and interatomic distances, including to H/D or Li** `bond_length` | Å | Calculated from the lattice parameters and refined positions; more accurate than with X-rays for light atoms thanks to their scattering length comparable to that of heavy atoms. | N1, N8 |
| **Similarity between structural models** `structure_similarity` |  | Comparison of refined structures (atomic displacements, spontaneous strain) from the refinement results. | N4 |
| **Magnetic structure and moment per site (proposed extension of the magnetic property)** `magnetic` | μB | Refinement of the magnetic reflections (scattering by the neutron moment); the vocabulary currently attaches magnetic only to magnetometry, this attachment is proposed here. | N1, N5 |

## Settings

### Essential (6)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Source and instrument: reactor or spallation source, name of the facility and diffractometer (D2B, HRPD, POLARIS, BT-1, ECHIDNA…)**<br/>`beamline` |  | instrument | The instrument sets the resolution (very different between a high-resolution diffractometer and a high-flux instrument), the accessible d range and the profile function to use in the refinement; the IUCr guidelines treat fixed wavelength and time of flight separately. Without the name of the instrument, a reader cannot find either the instrumental profile or the measured range. | N2, N4 |
| **Wavelength (fixed-wavelength instrument) or time-of-flight range and detector banks (time of flight)**<br/>`radiation` | Å | instrument | At fixed wavelength, λ converts 2θ into d and must be refined or calibrated on a standard, the nominal value of the monochromator not being accurate enough for absolute lattice parameters. In time of flight, the time → d conversion depends on calibration constants specific to each bank (DIFC, DIFA, ZERO). The wavelength also sets the absorption, proportional to λ for most elements (Copley). | N1, N4 |
| **Container: vanadium, aluminum, zero-scattering Ti-Zr alloy, silica; diameter and wall thickness; sealed assembly (glove box, indium)**<br/>`sample_container` |  | sample | Vanadium scatters almost only incoherently and gives practically no Bragg reflections, hence its common use (Copley); aluminum or copper from a sample environment add reflections that must be excluded or refined. The diameter sets the absorption correction and contributes to peak width. Air-sensitive samples (hydrides, battery materials) must be sealed in a glove box, which must be stated. | N1, N8 |
| **Isotopic substitution: deuteration (D instead of H), 7Li instead of natural lithium, 11B, other isotopes**<br/>`isotopic_substitution` |  | sample | Hydrogen has an incoherent cross-section of about 80 barns that creates a very high background; samples are therefore deuterated or D2 is loaded instead of H2 (Copley; Peterson et al.). 6Li, 10B, cadmium or gadolinium absorb strongly and require an enriched isotope or an absorption correction. The isotopic composition also changes the scattering lengths to enter in the refinement (Sears 1992). This is a synthesis step in its own right, often described only in the supplement. | N1, N3, N8 |
| **Measurement temperature and environment (cryostat, furnace, gas or electrochemical cell), with loaded gas pressure**<br/>`measurement_temperature` | K | acquisition | Measurements are often made at low temperature (a few kelvins) to reduce thermal motion and locate adsorbed molecules or magnetic orders; positions, occupancies and lattice parameters depend on temperature. For a measurement under gas, the amount loaded per site (for example D2 per metal) is the variable of the experiment. | N8, N1 |
| **Refinement: Rietveld alone or combined with X-ray data, software (GSAS-II, FullProf, TOPAS, Jana), profile function (Gaussian, pseudo-Voigt, time-of-flight convolution), refined parameters and constraints**<br/>`profile_fitting` |  | data processing | The result of a neutron refinement depends on the starting model, the constraints (linked occupancies, shared displacement factors) and the instrument-specific profile function; a combined X-ray + neutron refinement constrains mixed occupancies better. The IUCr guidelines and Toby (2006) indicate what must be published to judge a refinement. | N4, N5, N7 |

### Recommended (7)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **2θ angular range or d range covered (per bank in time of flight)**<br/>`scan_range` | ° 2θ ; Å | acquisition | Small d values (high angles, backscattering banks) carry information on atomic displacements and thermal displacement factors; large d values are needed for magnetic reflections. A truncated range limits the number of independently refinable parameters. | N4, N1 |
| **Mass or volume of sample measured**<br/>`sample_amount` | g | sample | Since neutron scattering is weak, several grams of powder are usually required (the IUCr guidelines indicate samples markedly larger than for X-rays), which constrains the synthesis; the mass conditions counting statistics, absorption and multiple scattering. A synthesis made on a milligram scale and a 5 g neutron sample are not necessarily the same material. | N4 |
| **Acquisition time per pattern (or accumulated proton charge in time of flight, in µA·h)**<br/>`exposure_time` | h | acquisition | The duration sets the counting statistics and hence the uncertainty on the refined parameters, in particular the occupancies of light atoms; in time of flight, it is often expressed as proton charge on target, to be reported as is. | N4, N8 |
| **Standard: NIST SRM 640 silicon, LaB6 (11B-enriched) SRM 660, Na2Ca3Al2F14 (NAC), Y2O3; vanadium measurement for detector normalization**<br/>`instrument_standard` |  | calibration | The standard sets the wavelength (or the time → d constants) and the instrumental profile; NIST certifies SRM 640 for X-ray and neutron powder diffractometers. Measuring a vanadium rod normalizes detector efficiency. Without a standard, absolute lattice parameters are not comparable between instruments. | N6, N1 |
| **Absorption and multiple scattering correction (μR coefficient, cylindrical model)**<br/>`absorption_correction` |  | data processing | For samples containing Li, B, Cd, Gd or much hydrogen, absorption attenuates reflections differently depending on angle (or wavelength in time of flight) and biases thermal displacement factors and occupancies if not corrected. The IUCr guidelines make it a step of the refinement. | N1, N4 |
| **Scattering lengths used (Sears 1992 table or isotopic values)**<br/>`scattering_lengths` | fm | data processing | The refined occupancies are proportional to the scattering length contrast; two elements with close lengths (Mn −3.73 fm and Ti −3.44 fm) cannot be distinguished, and an enriched isotopic composition requires non-standard values to be entered. The reference table is that of Sears (1992), reproduced by NIST. | N3 |
| **Facility data reduction and refinement software**<br/>`software` |  | data processing | Neutron data go through a facility-specific reduction (vanadium normalization, detector grouping, container background correction) before refinement; naming the software allows the analysis to be redone on the deposited data. | N4 |

<details>
<summary>What each source contributes (8)</summary>

- **N1**: NIST practice guide: principles, sources and instruments, absorption (Li, B, Cd, Gd), incoherent scattering of hydrogen (~80 barns) and value of deuteration, vanadium containers, magnetic diffraction, Rietveld refinement. Accessible background reference for the grid.
- **N2**: Reference book on powder neutron diffraction and its applications (instruments, resolution, in situ studies, magnetic structures). Seen cited in "Neutron diffraction: a primer" (Z. Kristallogr. 2024) with the year 2012 (reprint); year of first edition and DOI to be checked from the PC.
- **N3**: Reference table of coherent and incoherent scattering lengths and absorption cross-sections of all elements and isotopes, used by refinement software.
- **N4**: IUCr recommendations, with specific sections for fixed-wavelength neutrons (Debye-Scherrer geometry, larger samples) and time of flight.
- **N5**: Founding paper on profile refinement, developed for nuclear and magnetic structures in neutron diffraction.
- **N6**: NIST states that its diffraction reference materials are used to evaluate X-ray and neutron powder diffractometers; certification of the silicon lattice parameter.
- **N7**: Interpretation of the agreement factors of a refinement and of their dependence on background and counting time.
- **N8**: Example of a complete protocol: vanadium container, wavelength 2.0787 Å, range 4–145° 2θ, loading of D2 (not H2, because of the incoherent scattering of H) at given D2/Cu ratios, measurement at 5 K; shows the effect of the amount loaded on site occupancy.

</details>
