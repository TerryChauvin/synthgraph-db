<!-- langues --><p align="center"><a href="../en/chemist_guide.md">English</a> · <a href="../guide_chimiste.md">Français</a> · <b>Español</b></p>

# Guía del químico: leer una ficha y consultar la base

Cifras a 17 de octubre de 2026 (`synthese.db`, consultas SELECT de solo lectura). Para el método: [methodologie.md](methodology_v1.md). Para lo que no hay que creer sin verificar: [limites_et_avertissements.md](limits.md).

## 1. Leer una ficha

Cada publicación tiene una ficha `donnees/fiches/<PMCID>.md` (270 fichas), generada por `python3 -I programmes/fiche.py <PMCID>`. Ejemplo corto y limpio: `donnees/fiches/PMC6199062.md`. Orden de una ficha:

1. **Antes de repetir**: los límites de reproducibilidad y las consignas de seguridad. Léanse primero.
2. **Resumen, objetivo, por qué estos datos, comparación de las ramas, tendencia observada**: interpretaciones en francés, separadas de los datos.
3. **Una sección por ruta**: material, método, completitud, rendimiento, tabla de reactivos, etapas numeradas con sus parámetros, cada uno seguido de la cita del artículo.

Regla de lectura: **la cita es la que manda**. Si a su juicio el valor y la cita difieren, crea la cita y notifíquelo.

## 2. El vocabulario de la base

| Término | Significado |
|---|---|
| **`not_stated`** (mostrado como **no citado**) | Información buscada y ausente del artículo (o solo implícita). No es cero ni «por defecto»: le corresponde a usted determinarla. La tabla `not_stated` (15 214 líneas) enumera, por ruta, los reactivos, etapas o magnitudes que faltan (`scope` = `reagent`, `step` o `route`). |
| **Ruta base / rama** | Una ruta base es el protocolo completo. Una rama (`parent_route_id` no nulo) solo describe lo que cambia respecto a su ruta madre: temperatura, duración, reactivo, relación… La tabla `route_variations` da el valor de la rama y el de la madre. Los parámetros no redefinidos son los de la madre (columna `overridden_by_branch` de `v_route_complete`). |
| **Duda** (`doubts`) | Ambigüedad encontrada en la extracción (unidad dudosa, atribución de una fila de una tabla…). Todas tienen una resolución escrita salvo las de estado `open` (14 a 17/10/2026). |
| **`limite_reproductibilite`** | Anotación: lo que un químico debe saber antes de repetir (carencia, incoherencia del artículo, anexo ausente, precaución). Describe un límite; nunca corrige un valor. 2 399 en total. |
| **`from_figure`** | Valor leído en una figura, no escrito en el texto. La cita es entonces el pie de figura y `from_figure` da el panel («Fig. 3b»). Lectura aproximada (2 cifras significativas como máximo). A 17/10/2026: 3 416 resultados, 158 variaciones y 35 parámetros están marcados así (la columna está vacía para los valores escritos en el texto). |
| **`succeeded = 0`** | Ensayo fallido o producto no obtenido, conservado a propósito. |
| **Completitud** | Puntuación de 0 a 1 de lo que la ruta permite repetir. Una puntuación baja no es un error: el artículo está incompleto. |
| **Veredicto de plausibilidad** | Juicio de la crítica científica por ruta: `coherente`, `douteuse`, `incoherente`, `inverifiable`. «douteuse» abarca sobre todo reservas (información que falta, control con varias variables). Los mecanismos (`mecanisme_analyse`) son **hipótesis**, no resultados. |

Tipos de anotación: `limite_reproductibilite`, `tendance_observee`, `mecanisme_analyse`, `mecanisme_auteurs`, `securite_analyse`, `securite_auteurs`, `comparaison_branches`, `pourquoi_ces_donnees`, `resume`, `objectif_etude`, `conclusion_auteurs`.

## 3. Cinco consultas SQL probadas

La base es un archivo SQLite: DB Browser for SQLite, DBeaver o Python (`sqlite3.connect("file:synthese.db?mode=ro", uri=True)`). Las cinco consultas siguientes se ejecutaron el 17/10/2026 sobre `PMC6199062` (Sb2S3 hidrotermal, temperatura 120/150/180 °C).

**1. Protocolo completo de una rama, con citas.**

```sql
SELECT step_order, action, parameter, value_num, value_text, unit, quote
FROM v_route_complete
WHERE pmcid = 'PMC6199062' AND branch_label = 'Sb2S3-150'
ORDER BY step_order;
```
Resultado: etapa 1 `dissolve` 15 min, etapa 3 `heat` 150 °C y 12 h, etapa 4 `wash`… cada una con su cita.

**2. Efecto de una variación sobre el resultado.**

```sql
SELECT branch_label, parent_label, branch_value, variation_unit, parent_value,
       property, outcome_value
FROM v_comparaison
WHERE pmcid = 'PMC6199062' AND parameter = 'temperature'
ORDER BY branch_label;
```
Ejemplo de línea: `Sb2S3-120` frente a `Sb2S3-150`, 120 °C frente a 150 °C, fase «orthorhombic Sb2S3 phase and monoclinic Sb8O11Cl2 phase», nanohilos de 80 a 100 nm.

**3. Lo que el artículo no dice.**

```sql
SELECT r.branch_label, n.scope, n.step_order, n.reagent, n.name
FROM not_stated n
JOIN synthesis_routes r ON r.id = n.route_id
JOIN papers p ON p.id = r.paper_id
WHERE p.pmcid = 'PMC6199062' AND n.status = 'non_cite';
```
Para la ruta `Electrode_Sb2S3`: rendimiento, colector, método de recubrimiento, secado, superficie del electrodo.

**4. Lo que hay que saber antes de repetir.**

```sql
SELECT r.branch_label, a.text
FROM annotations a
JOIN papers p ON p.id = a.paper_id
LEFT JOIN synthesis_routes r ON r.id = a.route_id
WHERE p.pmcid = 'PMC6199062' AND a.type = 'limite_reproductibilite';
```
`branch_label` vacío = límite válido para todo el artículo.

**5. Valores leídos en figuras (tómense con prudencia), o rutas bien documentadas de un método.**

```sql
SELECT p.pmcid, r.branch_label, o.property, o.value_num, o.unit, o.from_figure
FROM outcomes o
JOIN synthesis_routes r ON r.id = o.route_id
JOIN papers p ON p.id = r.paper_id
WHERE o.from_figure IS NOT NULL;
-- from_figure contient le panneau (« Fig. 3b »)
```
Variante para buscar rutas hidrotermales casi completas:
```sql
SELECT p.pmcid, r.branch_label, ROUND(r.completeness_score, 2) AS completude
FROM synthesis_routes r JOIN papers p ON p.id = r.paper_id
WHERE r.parent_route_id IS NULL AND r.completeness_score >= 0.9
  AND r.method LIKE '%hydrothermal%';
```

## 4. Leer `compare.py`

`python3 -I programmes/compare.py "ZnO"` enumera las **rutas base** cuyo material (nombre o fórmula) contiene la palabra completa pedida: 31 rutas base para «ZnO» a 17/10/2026. Para cada una: publicación, etiqueta, número de ramas, material y fase, `méthode`, `conditions` (temperatura, duración, pH, atmósfera por etapa, forma `étape:paramètre=valeur`) y `résultats` (propiedad=valor). Uso: comparar las condiciones que distintos equipos utilizan para un mismo material y detectar un valor muy alejado de los demás. Atención: en una fórmula las mayúsculas cuentan («Ag» no devuelve ni «fragment» ni «AgCl»), y dos publicaciones solo son comparables si sus escalas y magnitudes medidas lo son; lea la cita antes de concluir.
