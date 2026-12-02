# INFORME E2 — REVISIÓN INTUITIVA POR PANTALLA

## Resumen
- **Pantallas revisadas:** 1 (CLI — Menú Principal, estado "buffer vacío").
- **Problemas nuevos detectados:** 3 confirmados + 1 parcial (prevención vs reporte).
- **Gravedad dominante:** Media (2 de 3), seguida de Baja (1).
- **Limitación:** solo se dispone de la pantalla del menú; los flujos de escaneo, guardado, limpieza y errores no son visibles en la captura, por lo que su evaluación visual queda pendiente (varios ya cubiertos estáticamente por E1).

## Hallazgos por pantalla

| # | Pantalla | Área | Heurística | Problema | Gravedad | Corrección mínima |
|---|---|---|---|---|---|---|
| 1 | Menú Principal | Opción `3. Guardar buffer (JSON / YAML / TXT)` | 3 — Prevención de errores | La opción aparece habilitada aunque el buffer está vacío; invita a una acción sin efecto y no señala indisponibilidad. | Media | Añadir junto a la opción: `(buffer vacío)` o `(sin datos)` cuando no haya keys. |
| 2 | Menú Principal | Opción `4. Limpiar buffer` | 3 — Prevención de errores | Acción destructiva ofrecida sin confirmación previa ni indicación de que el buffer está vacío; no anticipa la pérdida. | Media | Mostrar `(buffer vacío)` junto a la opción y, con datos, confirmación inline `¿Limpiar N proveedor(es)? [s/n]`. |
| 3 | Menú Principal | Título / cabecera (`BUFFER MODE`, "buffer") | 2 — Coincidencia sistema/mundo real | "Buffer" y "BUFFER MODE" son jerga técnica; el usuario no desarrollador no sabe qué representa. | Baja | Sustituir por `MODO ACUMULADOR` o añadir `(Buffer = resultados pendientes de guardar)`. |

**Problema parcial (no se lista como nuevo para evitar duplicidad):**
- **Menú Principal — prompt `Seleccione [1-5]:`**: tras una entrada inválida el prompt no expone el estado de error → **ya cubierto en E1 (#11)**. Se registra solo como observación de que E1 describe el mensaje posterior, no el prompt en sí.

## Cruce con E1

**Confirmados visualmente por E2 (no repetidos como hallazgos nuevos, se validan):**
- **E1 #15** — Estado vacío sin próximo paso: visible en `[BUFFER] Vacío. Aún no hay keys validadas.` Sin embargo, se difiere como hallazgo porque E1 ya lo cubre; E2 confirma la carencia de guía.
- **E1 #11** — `[!] Entrada inválida.` sin decir qué se esperaba: coherente con el prompt `Seleccione [1-5]:` que no anticipa el rango de error.
- **E1 #8** — Limpieza sin conteo de pérdida: E2 confirma que la opción 4 no previene; E1 cubre el reporte posterior. Son complementarios, no duplicados.

**No confirmables visualmente (requieren ejecución o capturas adicionales):**
- **E1 #1, #2, #3, #4, #16** (fallos silenciosos, TLS, fallback, ráfaga `[FAIL]`): no visibles en el menú; requieren captura del flujo `scan_and_test`.
- **E1 #5** (JSON/YAML malformado reportado como "sin keys"): requiere captura del flujo de escaneo de archivo.
- **E1 #6** (excepción cruda en `main()`): requiere forzar un error inesperado.
- **E1 #7** (proveedor no soportado con `prov_id` crudo): requiere captura de `mode_scan_file`.
- **E1 #9** (salida sin guardar): requiere captura del flujo de salida con `n`.
- **E1 #10, #13** (detección de proveedor y formato de key): requieren captura de `mode_individual_api_key`.
- **E1 #12** (guardado sin conteo/sobrescritura): requiere captura del flujo de guardado.
- **E1 #14** (directorio sin archivos): requiere captura de `mode_scan_file` sin JSON/YAML.

**No cubiertos por E1 y detectados en E2 (nuevos):** #1, #2, #3 de la tabla anterior.

## Pantallas o flujos que faltan revisar
1. **Flujo `scan_and_test`** — captura de la ráfaga de `[FAIL]` y del resumen final (valida E1 #1, #2, #3, #4, #16).
2. **Carga de archivo de configuración** — captura con JSON/YAML malformado y con archivo sin keys (valida E1 #5).
3. **`mode_scan_file`** — captura de proveedor no soportado y de directorio sin archivos (valida E1 #7, #14).
4. **`mode_individual_api_key`** — captura de detección de proveedor fallida, key vacía y entrada inválida (valida E1 #10, #11, #13).
5. **Flujo de limpieza de buffer (opción 4)** — captura con buffer con datos para verificar confirmación y conteo (valida E1 #8 y el hallazgo #2 de E2).
6. **Flujo de guardado (opción 3)** — captura con buffer con datos y con archivo existente (valida E1 #12).
7. **Salida sin guardar (opción 5 con `n`)** — captura del aviso de pérdida (valida E1 #9).
8. **Menú Principal ante excepción inesperada** — captura del mensaje crudo (valida E1 #6).
9. **Prompt `Seleccione [1-5]:` tras entrada inválida** — captura para verificar si el prompt expone el estado de error o solo se repite.

> **Recomendación para E3:** antes de implementar, definir la taxonomía de motivos de error (E1 #16) y la política TLS (#3), ya que condicionan las correcciones mínimas de la mayoría de capturas pendientes. Asimismo, resolver si "buffer" es término de producto aceptado o debe sustituirse (hallazgo #3 de E2) para evitar correcciones contradictorias entre pantallas.