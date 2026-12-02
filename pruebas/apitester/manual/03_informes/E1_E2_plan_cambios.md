# MAPA DE MEJORAS — apitester (Fase 1: E1 + E2)

Proyecto: apitester
Fecha: 2026-12-02
Fuentes: Informe E1 (16 hallazgos) + Informe E2 (3 hallazgos nuevos, 2 parciales)
Total: 17 hallazgos (16 de E1 + 3 de E2, menos 2 parciales que ya estaban en E1)

---

## Causa raíz principal

**#16: Ausencia de taxonomía de errores red/auth/TLS.**
Resuelve: #1, #2, #3, #4.
Si se resuelve esta causa, se resuelven 5 hallazgos de una vez.

---

## Cambios mínimos agrupados por causa

### Grupo A — Taxonomía de errores (resuelve #1, #2, #3, #4, #16)

**Cambios:**
1. Definir un mapeo de excepción → motivo corto (HTTP 401 = API key inválida, timeout = tiempo de espera agotado, TLS = error de certificado, etc.).
2. Propagar el motivo al print de `[FAIL]`: `[FAIL] (HTTP 401: API key inválida)` en lugar de `[FAIL]` solo.
3. Añadir resumen final en `scan_and_test()`: `[RESUMEN] {ok} válidos, {fail} fallidos. Motivo más común: {motivo}.`
4. Añadir aviso de TLS desactivado al inicio de `scan_and_test()`: `[i] Verificación TLS desactivada (modo compatible).`

**Archivos/funciones:** `list_remote_models()`, `test_single_model()`, `scan_and_test()`.

---

### Grupo B — Confirmación de pérdida (resuelve #8, #9, E2-1, E2-2)

**Cambios:**
1. Limpiar buffer (opción 4): añadir conteo de lo eliminado. `[OK] Buffer limpiado ({n} proveedor(es), {m} modelo(s) eliminados).`
2. Salir sin guardar (opción 5 + "n"): añadir aviso de buffer descartado. `[!] Buffer descartado: {n} proveedor(es) y {m} modelo(s) no se guardaron.`
3. Opción 3 del menú: añadir `(buffer vacío)` cuando no haya datos.
4. Opción 4 del menú: añadir `(buffer vacío)` cuando no haya datos y confirmación inline si hay datos: `¿Limpiar N proveedor(es)? [s/n]`.

**Archivos/funciones:** `main()`, menú principal.

---

### Grupo C — Mensajes de error orientados al usuario (resuelve #5, #6, #7, #10, #11, #13)

**Cambios:**
1. JSON/YAML malformado (#5): distinguir "archivo ilegible" de "sin keys". `[!] No se pudo leer {archivo}: {motivo}. Verifica que sea JSON/YAML válido.`
2. Excepción cruda (#6): añadir acción sugerida. `[!] Error inesperado: {str(e)}. Puedes reintentar o volver al menú.`
3. Proveedor no soportado (#7): listar los soportados. `[!] Proveedor 'foo' no soportado. Soportados: gemini, openrouter, groq, openai, anthropic, nvidia, together, deepseek, qwen, siliconflow, cohere, mistral.`
4. Detección fallida (#10): explicar por qué. `[!] No se pudo detectar proveedor automáticamente (DeepSeek, Qwen y Mistral no tienen patrón de autodetección). Selecciona el proveedor manualmente.`
5. Entrada inválida (#11): indicar rango esperado. `[!] Entrada inválida. Ingresa un número entre 1 y {len}.`
6. API key vacía (#13): añadir pistas de formato. `[!] API key vacía. Ejemplos: Gemini empieza con 'AIza', OpenRouter con 'sk-or-v1-', Groq con 'gsk_', OpenAI con 'sk-'.`

**Archivos/funciones:** `parse_json_clean()`, `parse_yaml_clean()`, `main()`, `mode_scan_file()`, `mode_individual_api_key()`.

---

### Grupo D — Estados vacíos con guía (resuelve #14, #15, E2-3)

**Cambios:**
1. Directorio sin archivos (#14): añadir ruta y próximo paso. `[!] No se encontraron archivos .json/.yaml/.yml en {os.getcwd()}. Copia tu archivo de configuración a esta carpeta o usa la opción 2 (API key individual).`
2. Buffer vacío (#15): añadir guía de opción 1 u 2. `[BUFFER] Vacío. Empieza con la opción 1 (escanear archivo) o la opción 2 (probar API key individual).`
3. Jerga "buffer" (E2-3): sustituir por "MODO ACUMULADOR" o añadir explicación. `(Buffer = resultados pendientes de guardar)`.

**Archivos/funciones:** `mode_scan_file()`, `show_buffer_summary()`, cabecera del menú.

---

## Pendiente de evidencia

Estos hallazgos requieren capturas o ejecución para confirmar, pero los cambios mínimos ya están sugeridos y se pueden aplicar sin esperar:

- #5: JSON/YAML malformado (requiere captura de escaneo con archivo roto).
- #6: excepción cruda (requiere forzar error inesperado).
- #7: proveedor no soportado (requiere captura de `mode_scan_file`).
- #9: salida sin guardar (requiere captura de salida con "n").
- #10, #13: detección de proveedor y formato de key (requieren captura de `mode_individual_api_key`).
- #12: guardado sin conteo (requiere captura de guardado con datos).
- #14: directorio sin archivos (requiere captura de `mode_scan_file` sin archivos).

**No bloquean la implementación.** Los cambios ya están definidos; la evidencia solo confirma que los mensajes actuales son los que se ven.

---

## Orden de implementación sugerido

1. **Grupo A** (taxonomía de errores): resuelve 5 hallazgos de una vez. Es el de mayor impacto.
2. **Grupo B** (confirmación de pérdida): resuelve 4 hallazgos. Es el de mayor gravedad media.
3. **Grupo C** (mensajes de error): resuelve 6 hallazgos. Son cambios de texto, bajo esfuerzo.
4. **Grupo D** (estados vacíos): resuelve 3 hallazgos. Son cambios de texto, bajo esfuerzo.

**Total: 17 hallazgos agrupados en 4 grupos, con cambios mínimos concretos y orden de implementación.**

---

## Cómo usar este mapa en un hilo de IA

1. Abre un hilo nuevo (hilo de implementación, no de auditoría).
2. Pega este mapa.
3. Pega el código de `apitester.py` (o la función que quieras modificar).
4. Pide: "Aplica los cambios del Grupo A al código. Devuelve el código modificado con los cambios marcados."
5. Revisa el código, applícalo, y repite con el Grupo B, C, D.

**No necesitas E3 ni E4 para empezar.** El mapa ya es accionable. E3 y E4 añadirían validación por recorrido y priorización por gravedad, pero no son obligatorios para esta CLI.