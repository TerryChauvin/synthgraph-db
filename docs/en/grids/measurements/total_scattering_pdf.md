<!-- langues --><p align="center"><b>English</b> · <a href="../../../../grilles/mesures/total_scattering_pdf.md">Français</a> · <a href="../../../es/grids/measurements/total_scattering_pdf.md">Español</a></p>

# Total scattering and pair distribution function (PDF)

`total_scattering_pdf` · [Back to the measurement grids](README.md)

> Gives the distances between atoms, even in a disordered or nanometric solid.

| Grid record | |
|---|---|
| **Status** | 🟡 To be validated |
| **Validated by** | no one so far |
| **Written by** | a Claude Opus agent, on 2026-11-03 |
| **Common rules** | 36 decisions by the project author, applied on 2026-12-14 ([details](../decisions.md)) |
| **Contents** | 7 essential, 5 recommended |
| **Sources** | 5, of which 0 checked against Crossref |

## Sources

| N° | Source | Type | Link | Checked |
|---|---|---|---|---|
| P1 | Egami T., Billinge S. J. L., Underneath the Bragg Peaks: Structural Analysis of Complex Materials, 2e éd., Pergamon Materials Series vol. 16, Elsevier, 2012. | reference book | [link](https://www.sciencedirect.com/bookseries/pergamon-materials-series/vol/16/suppl/C) | not yet |
| P2 | Keen D. A., A comparison of various commonly used correlation functions for describing total scattering, Journal of Applied Crystallography 34 (2001) 172–177. | review | [DOI](https://doi.org/10.1107/S0021889800019993) | not yet |
| P3 | Chupas P. J., Qiu X., Hanson J. C., Lee P. L., Grey C. P., Billinge S. J. L., Rapid-acquisition pair distribution function (RA-PDF) analysis, Journal of Applied Crystallography 36 (2003) 1342–1347. | seminal article | [DOI](https://doi.org/10.1107/S0021889803017564) | not yet |
| P4 | Juhás P., Davis T., Farrow C. L., Billinge S. J. L., PDFgetX3: a rapid and highly automatable program for processing powder diffraction data into total scattering pair distribution functions, Journal of Applied Crystallography 46 (2013) 560–566. | article on the effect of a parameter | [DOI](https://doi.org/10.1107/S0021889813005190) | not yet |
| P5 | Farrow C. L., Juhás P., Liu J. W., Bryndin D., Božin E. S., Bloch J., Proffen Th., Billinge S. J. L., PDFfit2 and PDFgui: computer programs for studying nanostructure in crystals, Journal of Physics: Condensed Matter 19 (2007) 335219. | article on the effect of a parameter | [DOI](https://doi.org/10.1088/0953-8984/19/33/335219) | not yet |

## Explanation

The whole scattered intensity, Bragg reflections and diffuse scattering, is measured up to a large momentum transfer Q (high-energy synchrotron X-rays, several tens of keV, or time-of-flight neutrons), corrected and normalized into the structure factor S(Q), then Fourier transformed into the pair distribution function G(r) = (2/π)∫Q[S(Q)−1]sin(Qr)dQ. G(r) directly gives the interatomic distances and their number: it describes the local order of disordered, amorphous or nanometric materials that Bragg refinement does not describe. It is analyzed by fitting a model in real space ("small box", PDFgui) or by large-box modeling (RMC).

**What the grid covers.** Included: X-ray PDF (synchrotron, laboratory with Mo or Ag anode) and neutron PDF, in situ measurements, real-space fits and model comparisons. Excluded: Bragg refinement alone (XRD, neutron_diffraction), small-angle scattering (SAXS), EXAFS (XAS), which also gives local order but per absorbing element.

## Measured properties

| Property | Unit | How it is obtained | Sources |
|---|---|---|---|
| **Position of a G(r) peak and assigned pairs** `pdf_peak_distance` | Å | Read directly on G(r): each peak corresponds to an interatomic distance; the area gives the coordination number weighted by the scattering factors. The r resolution is limited by Qmax, and termination ripples may create false peaks. | P1, P2 |
| **Real-space fit result (Rw, refined parameters)** `structure_fit` | % | Weighted agreement factor Rw of the "small box" fit over a given r range; Rw values of a PDF, generally much higher, cannot be compared with those of a Bragg Rietveld refinement. The vocabulary files this result under rietveld_fit; a specific name (pdf_fit) might be preferable. | P5 |
| **Local or average lattice parameters refined in real space** `lattice_parameter` | Å | Fit of a crystalline model to G(r) over an r range; a difference between the cell fitted at short and long distance signals a local distortion. | P5, P1 |
| **Comparison of structural models at the local scale** `structure_similarity` |  | Comparison of Rw values or fitted distances of several models over the same r range; depends on the parameters released in each model. | P5 |
| **Coherent domain diameter from the damping of G(r) (proposed extension)** `crystallite_size` | nm | Diameter parameter of a spherical envelope multiplying the PDF of an infinite crystal (PDFgui); it is separable from instrumental damping only if Qdamp has been fixed on a standard. The vocabulary does not yet attach crystallite_size to this technique. | P5, P1 |

## Settings

### Essential (7)

Every cell must be filled in: quoted value, "not stated" or "not applicable".

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Radiation: X-ray energy or wavelength (or time-of-flight neutrons)**<br/>`radiation` | keV ; Å | instrument | The maximum accessible Q equals 4π/λ: a Cu anode (λ ≈ 1.54 Å) caps at about 8 Å⁻¹, insufficient for a resolved PDF, whereas a high-energy synchrotron beam allows more than 25 Å⁻¹ (Chupas et al. 2003). The energy also conditions absorption, fluorescence and Compton scattering to be corrected. It is the first piece of data a reader must know to judge the r resolution. | P1, P3 |
| **Sample-to-detector distance and its calibration (CeO2, LaB6, Ni)**<br/>`sample_to_detector_distance` | mm | calibration | With an area detector, the distance sets both the Q range covered (short distance to reach a large Q) and the Q resolution (large distance for resolution). It is calibrated, together with the beam center and detector tilt, on a standard powder; a calibration error stretches the whole r distance scale. | P3, P1 |
| **Calibration and instrumental resolution standard (Ni, CeO2, LaB6 NIST SRM 660) and Qdamp, Qbroad values from its fit**<br/>`instrument_standard` |  | calibration | Fitting the PDF of a well-crystallized standard fixes the damping (Qdamp) and broadening (Qbroad) parameters linked to Q resolution, which are then held for the sample: without them, the decay of G(r) with r would be wrongly attributed to a small domain size. PDFgui explicitly provides these experimental parameters. | P5, P1 |
| **Container: Kapton, silica or borosilicate capillary, diameter and thickness; empty capillary measured**<br/>`sample_container` |  | sample | The scattering of the empty capillary is superimposed on that of the sample and must be measured under the same conditions and then subtracted; a glass capillary brings its own PDF peaks (Si–O at 1.6 Å). The diameter sets the absorption and the amount of material in the beam. | P1, P4 |
| **Measured Q range and Qmax retained for the Fourier transform (Qmin–Qmax)**<br/>`scan_range` | Å⁻¹ | data processing | The real-space resolution is about 2π/Qmax and truncation at Qmax creates spurious ripples around the G(r) peaks; two PDFs calculated with different Qmax cannot be compared. The retained Qmax, often lower than the measured Qmax to cut noise, must be published. | P1, P4, P2 |
| **Data reduction: azimuthal integration, background subtraction, declared chemical composition, corrections (Compton, polarization, absorption) or ad hoc correction (rpoly parameter), software (PDFgetX3, GudrunX, xPDFsuite)**<br/>`pdf_data_reduction` |  | data processing | Normalizing I(Q) into S(Q) requires the sample composition and a set of corrections; PDFgetX3 replaces them with an ad hoc filtering of the slowly varying signal, controlled by the rpoly parameter, and gives PDFs almost identical to classical methods (Juhás et al.). A wrong composition changes the scale of G(r) and the refined displacement factors. | P4, P1 |
| **Real-space fit: model (starting structure, space group, spherical nanoparticle), fitted r range, refined parameters (cell, positions, Uiso, delta2, particle diameter), software (PDFgui/PDFfit2, DiffPy-CMI, TOPAS, RMCProfile)**<br/>`fitting`<br/>*only if: structural model refined* |  | data processing | The result depends on the fitted r range (a model may suit short distances and fail beyond, which is the information sought), on the released parameters and on atomic correlations (delta1, delta2). PDFfit2 refines lattice parameters, positions, anisotropic displacement factors and experimental effects; without these choices, the published Rw cannot be interpreted. | P5, P1 |

### Recommended (5)

Recorded only if the article gives them.

| Setting | Unit | Category | Why it matters | Sources |
|---|---|---|---|---|
| **Facility and beamline (11-ID-B at APS, ID15 at ESRF, P02.1 at PETRA III…) or neutron instrument**<br/>`beamline` |  | instrument | The beamline sets the available energy, the detector and the Q resolution, hence the instrumental damping of the PDF (Qdamp parameter); knowing it allows the instrumental values published for that line to be used. | P3 |
| **Two-dimensional detector (image plate, amorphous Si flat panel) or point scanning**<br/>`detector` |  | instrument | The rapid acquisition method (RA-PDF) relies on a 2D detector covering a wide angular range, with measurement times from a second to a few tens of seconds (Chupas et al. 2003); the detector imposes its own corrections (polarization, oblique angle, non-linearity) and its Q resolution. | P3 |
| **Exposure time per pattern and number of summed frames**<br/>`exposure_time` | s | acquisition | The statistics at high Q, where the intensity is weak and multiplied by Q in the transform, govern the noise of the PDF; Chupas et al. obtain quality PDFs in one to a few tens of seconds at a synchrotron, but a laboratory source requires hours. | P3 |
| **Measurement temperature and environment (cryostat, furnace, in situ cell)**<br/>`measurement_temperature` | K | acquisition | The width of G(r) peaks contains thermal motion: a low-temperature measurement separates static disorder from thermal disorder better. In situ measurements (crystallization, reduction) follow the change in distances with time or temperature. | P1 |
| **Correlation function presented and normalization: G(r), g(r), D(r), T(r)**<br/>`pdf_function_definition` |  | data processing | Several correlation functions coexist, with different definitions and normalizations, which creates confusion in the literature (Keen 2001): the height or area of a peak can be compared only when the function is known. | P2 |

<details>
<summary>What each source contributes (5)</summary>

- **P1**: Reference book on the method: theory of total scattering and PDF, X-ray, neutron and electron experiments, data reduction, extraction of structural information, nanoparticles. DOI of the book not recorded.
- **P2**: Consistent set of definitions of the correlation functions (G(r), g(r), D(r), T(r)) and comparison with competing definitions.
- **P3**: Rapid acquisition method with high-energy X-rays and 2D detector (Qmax up to 28.5 Å⁻¹, one to a few tens of seconds), now common practice at synchrotrons.
- **P4**: Most widely used reduction software; describes the ad hoc correction and the effect of the computation parameters (including Qmax and rpoly) on the resulting PDF.
- **P5**: Reference real-space fitting program: structural parameters, atomic correlations and experimental factors (Qdamp, Qbroad), nanoparticle envelope.

</details>
