# PLAN DE CAMBIOS MÍNIMOS

## Lista fusionada priorizada (E1 + E2 + E3)

> **Nota:** E3 (recorrido cognitivo) no fue adjuntado en el material. La fusión se hace con E1 y E2 únicamente. Los ítems marcados como **(E3 pendiente)** quedan como hipótesis abiertas hasta recibir E3.

### Prioridad 1 — Se resuelve con texto/posición/valor predeterminado (sin desarrollo)

| # | Hallazgo | Fuente | Acción mínima (una frase) |
|---|---|---|---|
| 1 | Errores crudos de red/API sin explicación (E1#1) | E1 | Anteponer línea llana: `[!] No se pudo validar la key (key inválida, sin cuota o sin conexión).` |
| 2 | `except Exception` vuelca texto crudo (E1#2) | E1 | Anteponer `[!] Ocurrió un error inesperado. Revise los datos ingresados.` |
| 3 | `[FAIL]` sin motivo (E1#3) | E1 | Etiquetar con causa corta: `[FAIL: 401]`, `[FAIL: timeout]`, `[FAIL: sin respuesta]`. |
| 4 | Fallo silenciado en `list_remote_models()` (E1#4) | E1 | Imprimir `[!] No se pudo consultar el catálogo de modelos.` en el `except`. |
| 5 | Fallback a `default_model` sin aviso (E1#5) | E1 | Avisar: `[!] Catálogo no disponible; se probará solo el modelo por defecto (<modelo>).` |
| 6 | Estado vacío sin guía en escaneo de archivo (E1#6) | E1 | Añadir: `Verifique "apiKey" (JSON) o "apiKey:" en "models" (YAML).` |
| 7 | Proveedor no soportado sin lista válida (E1#7) | E1 | Añadir la lista de IDs de proveedor soportados al mensaje. |
| 8 | `FAIL` sin distinguir causas (E1#8) | E1 | Añadir causas probables (key inválida, sin cuota, catálogo caído) y qué verificar. |
| 9 | Buffer vacío en opción 3 sin primer paso (E1#9) | E1 | Añadir: `Use opción 1 (escanear) o 2 (probar key).` |
| 10 | `[BUFFER] Vacío` sin orientar flujo (E1#10) | E1 | Añadir: `Comience con la opción 1 o 2 del menú.` |
| 11 | Validación que solo marca en rojo (E1#11) | E1 | Cambiar a: `[!] Ingrese un número entre 1 y <N>.` |
| 12 | API key vacía sin formato ni salida (E1#12) | E1 | Ampliar: `Péguela completa o escriba 'v' para volver.` |
| 13 | Fallo de escritura no manejado (E1#13) | E1 | Mensaje propio: `[!] No se pudo guardar. Verifique permisos en "out".` |
| 14 | Salir sin advertir pérdida de buffer (E1#14) | E1 | Añadir: `[*] Saliendo sin guardar. El buffer se perderá.` |
| 15 | YAML sin comillas en `apiKey` (E1#15) | E1 | Comillar el valor: `apiKey: "{key}"`. |
| 16 | "BUFFER MODE" es jerga técnica (E2#1) | E2 | Cambiar a `MODO ACUMULADOR (Guarda resultados temporalmente)`. |
| 17 | Sin mensaje "Leyendo archivo..." al seleccionar (E2#2) | E2 | Añadir `[>] Leyendo config.json...` tras presionar Enter. |
| 18 | Volcado `[DEBUG]` tapa el progreso (E2#3) | E1+E2 | Indentar/colapsar el volcado crudo para que `[FAIL]` destaque. **Confirmado por 2 fuentes.** |
| 19 | Barra de progreso `[1/1]` se pierde (E2#4) | E2 | Prefijar línea fija: `Progreso: [1/1] Probando...`. |
| 20 | Selección de proveedor solo por número (E2#5) | E2 | Permitir escribir el nombre del proveedor (ej. "Google") además del número. |
| 21 | Menú de guardado sin resumen de qué se guarda (E2#6) | E2 | Añadir línea: `[BUFFER] Contiene 1 proveedor y 8 modelos listos para guardar.` |
| 22 | Confirmación de borrado no advierte irreversibilidad (E2#7) | E2 | Cambiar a: `¿Limpiar todo el buffer? Esta acción borrará las keys no guardadas permanentemente (s/n):`. **Gravedad alta confirmada.** |

### Prioridad 2 — Abandono inmediato (gravedad alta)

| # | Hallazgo | Fuente | Acción mínima |
|---|---|---|---|
| 23 | Errores crudos `[DEBUG]` que saturan pantalla (E1#1 + E2#3) | E1+E2 | **Confirmado por 2 fuentes** → aplicar correcciones #1 y #18 juntas. |
| 24 | Confirmación de borrado sin advertencia de pérdida permanente (E2#7) | E2 | Texto explícito de irreversibilidad (ver #22). |
| 25 | `[FAIL]` sin causa visible (E1#3 + E1#8) | E1 | Etiqueta de causa + causas probables (ver #3 y #8). |

### Prioridad 3 — Confirmado por varias fuentes (E1+E2)

| # | Hallazgo | Fuente | Acción mínima |
|---|---|---|---|
| 26 | Volcado crudo tapa progreso | E1+E2 | Indentar/colapsar (ver #18). |
| 27 | `[BUFFER] Vacío` no guía | E1+E2 | Texto de primer paso (ver #10). |
| 28 | `[FAIL]` sin motivo | E1+E2 | Etiqueta de causa (ver #3). |
| 29 | Falta advertencia al salir sin guardar | E1+E2 | Texto de advertencia (ver #14). |

### Prioridad 4 — Requiere desarrollo (solo si imprescindible)

| # | Hallazgo | Fuente | Justificación | Alternativa mínima descartada |
|---|---|---|---|---|
| 30 | Validación en tiempo real de selección de proveedor (E2#5) | E2 | Mejora UX, pero no bloquea | Escribir nombre además del número (texto, ya cubierto en #20). |
| 31 | Contador de progreso fijo persistente (E2#4) | E2 | Requiere reimprimir línea | Prefijo textual `Progreso: [i/N]` (cubierto en #19). |
| 32 | Colapsar volcado `[DEBUG]` con lógica condicional | E1+E2 | Requiere cambio de código | Indentación simple (cubierto en #18). |

---

## Cambios inmediatos (texto/posición/predeterminado)

| # | Cambio | Pantalla/archivo | Fuente | Esfuerzo |
|---|---|---|---|---|
| 1 | Mensaje llano ante error de red/API | `test_single_model()` | E1 | 1 línea |
| 2 | Mensaje llano ante excepción inesperada | `main()` | E1 | 1 línea |
| 3 | Etiqueta `[FAIL: causa]` | `scan_and_test()` | E1 | 1 línea |
| 4 | Aviso en `except` de catálogo | `list_remote_models()` | E1 | 1 línea |
| 5 | Aviso de fallback a modelo por defecto | `scan_and_test()` | E1 | 1 línea |
| 6 | Guía de formato en archivo sin keys | `mode_scan_file()` | E1 | 1 línea |
| 7 | Lista de proveedores válidos | `mode_scan_file()` | E1 | 1 línea |
| 8 | Causas probables en `FAIL` | `mode_scan_file()` / `mode_individual_api_key()` | E1 | 1 línea |
| 9 | Primer paso en buffer vacío (opción 3) | `main()` opción 3 | E1 | 1 línea |
| 10 | Primer paso en resumen de buffer | `show_buffer_summary()` | E1 | 1 línea |
| 11 | Mensaje de rango válido | `mode_scan_file()` | E1 | 1 línea |
| 12 | Formato y salida en key vacía | `mode_individual_api_key()` | E1 | 1 línea |
| 13 | Mensaje propio de fallo de escritura | `save_buffer_to_*()` | E1 | 1 línea |
| 14 | Advertencia al salir sin guardar | `main()` opción 5 | E1 | 1 línea |
| 15 | Comillar `apiKey` en YAML | `save_buffer_to_yaml()` | E1 | 1 línea |
| 16 | Renombrar "BUFFER MODE" | Encabezado | E2 | 1 línea |
| 17 | Mensaje "Leyendo archivo..." | Selección de archivos | E2 | 1 línea |
| 18 | Indentar volcado `[DEBUG]` | `test_single_model()` | E1+E2 | 1–2 líneas |
| 19 | Prefijo `Progreso: [i/N]` | Flujo de prueba | E2 | 1 línea |
| 20 | Aceptar nombre de proveedor | Selección de proveedor | E2 | 2–3 líneas |
| 21 | Resumen antes de guardar | Menú de guardado | E2 | 1 línea |
| 22 | Advertencia de borrado irreversible | Confirmación de limpieza | E2 | 1 línea |

## Cambios que requieren desarrollo (solo si son imprescindibles)

| # | Cambio | Justificación | Alternativa mínima descartada |
|---|---|---|---|
| 30 | Validación en tiempo real de proveedor | Mejora UX, no bloquea | Aceptar nombre además del número (texto). |
| 31 | Contador de progreso persistente | Requiere reimpresión de línea | Prefijo textual `Progreso: [i/N]`. |
| 32 | Colapsado condicional de `[DEBUG]` | Requiere lógica | Indentación simple. |

## Descartado por ahora

- **Rediseño de la barra de progreso** (E2#4): el prefijo textual `Progreso: [i/N]` resuelve el 80% con 1 línea; no justifica desarrollo.
- **Validación en tiempo real de selección de proveedor** (E2#5): aceptar el nombre del proveedor como texto es suficiente y sin desarrollo.
- **Colapsado inteligente de logs `[DEBUG]`**: la indentación simple basta; el colapso condicional requiere código y no es imprescindible.
- **Hallazgo E1#15 (YAML sin comillas)**: se mantiene como cambio inmediato (#15), pero **no se prioriza** hasta confirmar si los archivos de salida deben ser consumidos por otra herramienta (pregunta abierta de E1). Si no hay requisito de interoperabilidad, el esfuerzo es trivial pero la gravedad es baja.
- **Cambios en UI gráfica**: el producto es CLI; no aplica.

## Próxima validación con usuarios reales

**Hipótesis abiertas:**
1. ¿El usuario objetivo es técnico o no técnico? Determina la gravedad real de los mensajes `[DEBUG]` y la jerga "BUFFER MODE".
2. ¿Los archivos de salida (`out/*.json|yaml|txt`) deben ser válidos para otra herramienta? Determina si el hallazgo #15 (YAML sin comillas) es crítico o trivial.
3. ¿El script se usa sin documentación/README? Si es así, los estados vacíos (#9, #10, #6) son más graves.
4. ¿Cómo se comporta en Windows sin UTF-8 (`chcp 65001` fallido)? Verificar en terminal real si los `[DEBUG]` saturan o se corrompen.
5. **E3 pendiente**: el recorrido cognitivo no fue adjuntado; sus hallazgos podrían confirmar o reclasificar ítems de E1/E2. Validar con E3 antes de cerrar el plan.

**Validación recomendada:**
- Probar el flujo completo (escanear → probar key → guardar → limpiar buffer) con 2–3 usuarios reales, observando si los nuevos textos de estado vacío y advertencias de borrado cambian la conducta.
- Verificar en terminal Windows/Linux con y sin UTF-8 que el volcado `[DEBUG]` indentado ya no tapa el `[FAIL]`.
- Confirmar si el usuario entiende "MODO ACUMULADOR" vs "BUFFER MODE" en prueba de comprensión rápida.