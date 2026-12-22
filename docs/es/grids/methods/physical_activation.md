<!-- langues --><p align="center"><a href="../../../en/grids/methods/physical_activation.md">English</a> · <a href="../../../../grilles/methodes/physical_activation.md">Français</a> · <b>Español</b></p>

# Activación física (CO2, vapor de agua)

`physical_activation` · [Volver a las plantillas de método](README.md)

> El CO2 o el vapor de agua abre poros en un carbono a alta temperatura, sin agente químico.

| Ficha de la plantilla | |
|---|---|
| **Estado** | ⚪ Por redactar |
| **Validada por** | nadie por ahora |
| **Redactada por** | lista inicial creada el 14/12/2026, sin texto ni fuentes verificadas |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 5 esenciales, 2 recomendados |
| **Fuentes** | ninguna |

## Explicación

Desarrollo de la porosidad de un carbón por gasificación parcial bajo un gas oxidante (CO2, vapor de agua, aire) a alta temperatura, sin agente químico.

**Qué cubre la plantilla.** Incluidos: activación con CO2, con vapor, con aire, y la etapa física de una activación combinada. Excluidos: la activación con KOH, ZnCl2, H3PO4 (chemical_activation) y la carbonización sola (pyrolysis_carbonization).

**Pasos habituales**: `activate`, luego `heat`.

## Parámetros

### Esenciales (5)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Gas oxidante (CO2, H2O, aire) y pureza**<br/>`activating_gas` |  | activate | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Caudal del gas**<br/>`gas_flow` | mL/min | activate | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Temperatura de activación**<br/>`temperature` | °C | activate | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Duración de la activación**<br/>`duration` | h | activate | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Velocidad de calentamiento**<br/>`heating_rate` | °C/min | activate | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |

### Recomendados (2)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Atmósfera inerte durante la subida y el enfriamiento**<br/>`purge_atmosphere` |  | heat | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Masa de precursor tratada**<br/>`sample_mass` | g | activate | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |

## Resultados que registrar en el producto

- Grado de quemado (burn-off) `burn_off` (% en masa)
