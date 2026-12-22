# Lot A mesures : structure et microscopie (journal de rédaction)

Onze grilles écrites dans `grilles/mesures/` : XRD, neutron_diffraction, total_scattering_pdf, SAXS, SAED, TEM, SEM, EDS, AFM, optical_microscopy, profilometry. Une vingtaine de recherches web en tout ; Crossref et doi.org non consultés (`verifie: false` partout). Pas de champ `etapes_types` (sans objet pour une mesure).

## Choix de périmètre

- **XRD** couvre poudre, film (incidence rasante) et petits angles des mésophases ; Rietveld, quantification de phases, cristallinité et taille de cristallite y sont des réglages de traitement. La réflectivité X (XRR, épaisseur de films) n'a pas de technique : à créer si le corpus en contient. La PDF aux neutrons est rangée dans total_scattering_pdf, pas dans neutron_diffraction.
- **SAED** ne couvre que la diffraction en aire sélectionnée ; la FFT d'une image HRTEM va dans TEM (réglage `lattice_fringe_measurement`). EELS et EBSD n'ont pas de grille.
- **EDS** : nouveau réglage essentiel `host_microscope` (MEB massif ou MET lame mince), car la quantification n'a pas la même physique (ZAF/φ(ρz) ou Cliff-Lorimer). ISO 22309 ne couvre que Z ≥ 11 : les teneurs en C, N, O sont au mieux semi-quantitatives, ce que les extractions devraient signaler.
- **XRD `particle_size`** : le vocabulaire rattache particle_size à XRD ; je l'ai gardé dans `proprietes` avec la consigne de ranger une taille de Scherrer en `crystallite_size`.

## Noms

- Réglages communs proposés pour harmoniser les grilles : `instrument_model` (repris aussi par le lot voisin FTIR/Raman/UV-vis/XPS), `size_descriptor`, `size_statistic_reported`, `fields_of_view` (TEM, SEM, optique), `electron_dose` (TEM, SAED), `conductive_coating` (SEM, EDS), `analysis_area` (EDS, comme XPS), `sample_to_detector_distance` (SAXS, PDF), `scan_size`, `image_processing`, `roughness_parameter`, `objective` (AFM, profilométrie, optique).
- Je n'ai pas réemployé `scan_rate` (défini pour un balayage en potentiel) pour l'AFM : `line_scan_rate` (Hz) et `scan_speed` (µm/s, stylet) à la place.
- Le temps de comptage XRD, le live time EDS et la durée neutronique sont rangés sous `exposure_time` (définition du vocabulaire compatible) ; l'instrument neutronique sous `beamline` (« ligne de lumière ou source »).
- Rattachements de propriétés absents du vocabulaire, signalés « extension proposée » : magnetic ← neutron_diffraction ; crystallite_size ← total_scattering_pdf ; pore_diameter ← SAXS ; thickness_layers et aspect_ratio ← optical_microscopy ; thickness_layers ← profilometry. Le Rw d'un ajustement de PDF est rangé sous rietveld_fit faute de mieux (un `pdf_fit` serait plus juste).

## Sources

- Handbook trouvé pour XRD (Pecharsky & Zavalij ; Klug & Alexander vu en bibliographie), films (Birkholz), neutrons (Copley, guide NIST libre ; Kisi & Howard), PDF (Egami & Billinge), SAXS (Glatter & Kratky, Guinier & Fournet, vus en bibliographie), MET (Williams & Carter), MEB et EDS (Goldstein et al.), optique (Murphy & Davidson), profilométrie (guide NPL n° 37, libre). **Pas de handbook AFM trouvé** : le fond est Villarrubia (1997, NIST, libre) et ISO 11952.
- Normes citées : EN 13925, ISO 17867, ISO 25498, ISO 21363, ISO 19749, ISO 16700, ISO 13322-1, ISO 22309, ISO 15632, ISO 11952, ISO 21920-2/-3, ISO 25178-2/-601, ISO 5436-1, ISO 12179, ASTM E112, ASTM E766 ; matériaux NIST SRM 640g/660c/676a/1976c/1979/3600 et RM 8012, RM 8820 ; recommandations IUCr (McCusker 1999) et round robins IUCr (Balzar 2004, Madsen 2001).
- Sans DOI relevé : Klug & Alexander, Kisi & Howard (année 2008 à confirmer : la bibliographie consultée cite 2012), Sears 1992, Egami & Billinge, Glatter & Kratky, Guinier & Fournet, Beaucage 2004 (volume et pages non relevés), Zhang 2010, Cliff & Lorimer 1975, Madsen-Scarlett-Kern 2011, Geim & Novoselov 2007, Peterson 2006, toutes les normes. Newbury & Ritchie 2013 sans pagination.
- Le seuil « 6 000 / 61 000 particules » vient de la notice de l'édition 2004 d'ISO 13322 (page de l'ANSI), pas du texte de 2014 : à vérifier sur la norme.
- Retirés faute de source vue : résolutions instrumentales neutroniques chiffrées, plages de Rw de PDF, vitesses AFM usuelles, ordre de grandeur de l'effet de λc sur Ra.
