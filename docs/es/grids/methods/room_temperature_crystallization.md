<!-- langues --><p align="center"><a href="../../../en/grids/methods/room_temperature_crystallization.md">English</a> · <a href="../../../../grilles/methodes/room_temperature_crystallization.md">Français</a> · <b>Español</b></p>

# Cristalización en disolución a temperatura ambiente (MOF, COF, polímeros de coordinación)

`room_temperature_crystallization` · [Volver a las plantillas de método](README.md)

> Una red cristalina (MOF, COF) se forma por simple mezcla de las disoluciones, a 40 °C como máximo.

| Ficha de la plantilla | |
|---|---|
| **Estado** | ⚪ Por redactar |
| **Validada por** | nadie por ahora |
| **Redactada por** | lista inicial creada el 14/12/2026, sin texto ni fuentes verificadas |
| **Reglas comunes** | 36 decisiones del autor del proyecto, aplicadas el 14/12/2026 ([detalle](../decisions.md)) |
| **Contenido** | 8 esenciales, 2 recomendados |
| **Fuentes** | ninguna |

## Explicación

Cristalización de una red de coordinación o covalente por simple mezcla de los precursores en disolución, a una temperatura de 40 °C como máximo, sin recipiente cerrado (ZIF-8 o HKUST-1 a temperatura ambiente, COF en la interfaz).

**Qué abarca la plantilla.** Incluido: mezcla directa, difusión lenta, interfaz líquido-líquido, con o sin modulador. Excluido: la síntesis en autoclave (solvothermal), el calentamiento a reflujo (solution_reflux), el autoensamblaje de tensioactivos (self_assembly).

**Etapas habituales**: `dissolve`, después `mix`, después `add`, después `age`, después `stir`.

## Parámetros

### Esenciales (8)

Cada casilla debe rellenarse: valor citado, «no citado» o «no aplicable».

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Sal metálica y estado de hidratación**<br/>`metal_precursor` |  | dissolve | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Ligando orgánico**<br/>`linker` |  | dissolve | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Relación molar metal / ligando**<br/>`metal_linker_ratio` | mol/mol | mix | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Modulador (ácido monocarboxílico, base) y cantidad**<br/>`modulator` | equivalentes | add | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Disolvente o mezcla**<br/>`solvent` |  | dissolve | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Concentración de los precursores**<br/>`molar_concentration` | mol/L | mix | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Temperatura de cristalización**<br/>`temperature` | °C | age | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Duración de la cristalización**<br/>`duration` | h | age | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |

### Recomendados (2)

Se anotan solo si el artículo los indica.

| Parámetro | Unidad | Etapa | Por qué importa | Fuentes |
|---|---|---|---|---|
| **Orden de adición de las disoluciones**<br/>`addition_order` |  | add | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
| **Agitación durante la cristalización**<br/>`stirring_speed` | rpm | stir | Pendiente de redactar y documentar con fuentes (plantilla creada por la decisión v2.1). | ninguna |
