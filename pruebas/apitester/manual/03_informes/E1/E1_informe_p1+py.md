# Informe de análisis UX — apitester.py v4.0.0

**Nota previa:** el material entregado es una CLI (no UI web). Los 4 patrones se evalúan igual; "toast/estado/redirección" se traducen a "mensaje en consola / cambio de estado visible / retorno al menú". No hay logs de ejecución entregados, solo el código.

---

- **Ubicación:** `list_remote_models()` y `test_single_model()` — bloques `except Exception:` que hacen `return []` / `return False, 0`
- **Patrón:** 1
- **Problema:** cualquier fallo de red, key inválida, TLS o timeout se traga silenciosamente y se reporta como "modelo no válido", sin distinguir la causa.
- **Que ve el usuario hoy:** `[FAIL]` por cada modelo, seguido de `[FAIL] No se encontraron modelos válidos para {Proveedor}.` — sin indicar si fue key incorrecta, red caída, cuota agotada o TLS.
- **Corrección mínima sugerida:** capturar la excepción y propagar un motivo corto al print (p. ej. `[FAIL] (HTTP 401: API key inválida)` o `[FAIL] (timeout)`), reutilizando el mismo `print` existente. Solo cambio de texto del mensaje.

---

- **Ubicación:** `list_remote_models()` — `if not remote_models: remote_models = [PROVIDERS[provider_id]['default_model']]` (invocado desde `scan_and_test()`)
- **Patrón:** 1
- **Problema:** si la descarga del catálogo falla, el usuario no se entera: se cae a un único modelo por defecto como si fuera normal.
- **Que ve el usuario hoy:** `[>] Se encontraron 1 modelos. Probando cada uno...` (mensaje literal, incluso cuando la API de modelos falló).
- **Corrección mínima sugerida:** cuando el listado remoto venga vacío, imprimir una línea adicional: `[!] No se pudo listar el catálogo remoto; se probará solo el modelo por defecto ({model}).`

---

- **Ubicación:** `parse_json_clean()` y `parse_yaml_clean()` — `except Exception: pass`
- **Patrón:** 1
- **Problema:** un archivo JSON malformado, un YAML con indentación rota o un error de lectura se reportan como "sin keys", no como "archivo ilegible".
- **Que ve el usuario hoy:** `[!] No se encontraron API keys en el archivo.`
- **Corrección mínima sugerida:** conservar la excepción y cambiar el texto a: `[!] No se pudo leer {archivo}: {motivo}. Verifica que sea JSON/YAML válido.` Sin agregar funcionalidad.

---

- **Ubicación:** `mode_scan_file()` — `print("[!] Proveedor '{prov_id}' no soportado, omitiendo.")`
- **Patrón:** 1
- **Problema:** el mensaje es técnico (usa el `prov_id` crudo, no el nombre) y no dice qué proveedores sí están soportados ni cómo corregirlo.
- **Que ve el usuario hoy:** `[!] Proveedor 'foo' no soportado, omitiendo.`
- **Corrección mínima sugerida:** añadir la lista: `[!] Proveedor 'foo' no soportado. Soportados: gemini, openrouter, groq, openai, anthropic, nvidia, together, deepseek, qwen, siliconflow, cohere, mistral.` Reutilizar `PROVIDERS.keys()`.

---

- **Ubicación:** `mode_scan_file()` — `print("[!] No se encontraron archivos JSON o YAML en el directorio actual.")`
- **Patrón:** 4
- **Problema:** estado vacío sin guía: no indica en qué directorio se buscó ni qué debe hacer el usuario para tener archivos.
- **Que ve el usuario hoy:** `[!] No se encontraron archivos JSON o YAML en el directorio actual.`
- **Corrección mínima sugerida:** añadir ruta y sugerencia: `[!] No se encontraron archivos .json/.yaml/.yml en {os.getcwd()}. Copia tu archivo de configuración a esta carpeta o usa la opción 2 (API key individual).`

---

- **Ubicación:** `scan_and_test()` — `print("[FAIL]")` por cada modelo
- **Patrón:** 1
- **Problema:** "FAIL" no dice si el modelo no existe, no está disponible en el tier del usuario o la key no tiene permiso. Tampoco hay resumen final de fallos.
- **Que ve el usuario hoy:** una lista larga de `[FAIL]` sin causa agregada.
- **Corrección mínima sugerida:** al cerrar `scan_and_test()`, imprimir resumen: `[RESUMEN] {ok} válidos, {fail} fallidos. Motivo más común: {motivo}.` Reutilizando el motivo que se agregue en el hallazgo #1.

---

- **Ubicación:** `main()` — `elif opc == "4": BUFFER = {}` + `print("[OK] Buffer limpiado.")`
- **Patrón:** 2
- **Problema:** el éxito sí se anuncia, pero no se dice qué se perdió; un usuario nuevo puede borrar trabajo sin dimensión del alcance.
- **Que ve el usuario hoy:** `[OK] Buffer limpiado.` (sin conteo de lo eliminado).
- **Corrección mínima sugerida:** sustituir el texto por: `[OK] Buffer limpiado ({n} proveedor(es), {m} modelo(s) eliminados del buffer).` Calculado antes del `BUFFER = {}`.

---

- **Ubicación:** `main()` — salida con `opc == "5"` y respuesta `n` a "¿Guardar antes de salir?"
- **Patrón:** 2
- **Problema:** si el usuario dice "no guardar", el buffer se pierde sin confirmación adicional ni aviso explícito de la pérdida.
- **Que ve el usuario hoy:** `\n[*] Saliendo...` y cierre.
- **Corrección mínima sugerida:** añadir una línea antes de salir: `[!] Buffer descartado: {n} proveedor(es) y {m} modelo(s) no se guardaron.` Sin cambiar el flujo.

---

- **Ubicación:** `mode_individual_api_key()` — `if not api_key: print("[!] API key no puede estar vacía.")`
- **Patrón:** 3
- **Problema:** validación que solo rechaza sin explicar formato ni ejemplos de key aceptada para los proveedores con patrón conocido.
- **Que ve el usuario hoy:** `[!] API key no puede estar vacía.`
- **Corrección mínima sugerida:** añadir pista de formato: `[!] API key vacía. Ejemplos: Gemini empieza con 'AIza', OpenRouter con 'sk-or-v1-', Groq con 'gsk_', OpenAI con 'sk-'.`

---

- **Ubicación:** `mode_individual_api_key()` — rama "No se pudo detectar proveedor automáticamente"
- **Patrón:** 3
- **Problema:** no explica por qué no se detectó (p. ej. DeepSeek, Qwen y Mistral tienen `api_patterns: []`, por lo que nunca se autodetectan) y el usuario puede pensar que su key está mal.
- **Que ve el usuario hoy:** `[!] No se pudo detectar proveedor automáticamente.` seguido de la lista numerada.
- **Corrección mínima sugerida:** añadir la razón: `[!] No se pudo detectar proveedor automáticamente (algunos proveedores como DeepSeek, Qwen o Mistral no tienen patrón de autodetección). Selecciona el proveedor manualmente:` — solo texto.

---

- **Ubicación:** `mode_scan_file()` / `mode_individual_api_key()` — `except ValueError: print("[!] Entrada inválida.")`
- **Patrón:** 3
- **Problema:** "Entrada inválida" no dice qué se esperaba (número dentro del rango).
- **Que ve el usuario hoy:** `[!] Entrada inválida.`
- **Corrección mínima sugerida:** `[!] Entrada inválida. Ingresa un número entre 1 y {len}.` Usando la variable ya disponible en cada menú.

---

- **Ubicación:** `show_buffer_summary()` — `print("\n[BUFFER] Vacío. Aún no hay keys validadas.")`
- **Patrón:** 4
- **Problema:** estado vacío sin próximo paso; el usuario nuevo no sabe por dónde empezar (opción 1 vs 2).
- **Que ve el usuario hoy:** `[BUFFER] Vacío. Aún no hay keys validadas.`
- **Corrección mínima sugerida:** añadir guía: `[BUFFER] Vacío. Empieza con la opción 1 (escanear archivo) o la opción 2 (probar API key individual).`

---

- **Ubicación:** `main()` — `except Exception as e: print(f"[!] Error: {str(e)}")`
- **Patrón:** 1
- **Problema:** el mensaje propaga la excepción cruda (`str(e)`), que en muchos casos es un mensaje técnico de Python (`KeyError`, `TypeError`, ruta de traceback implícita) sin acción sugerida.
- **Que ve el usuario hoy:** `[!] Error: {mensaje técnico de Python}`
- **Corrección mínima sugerida:** mantener el detalle técnico pero añadir acción: `[!] Error inesperado: {str(e)}. Puedes reintentar o volver al menú con otra opción.`

---

- **Ubicación:** `save_buffer_to_json/yaml/txt()` — `print(f"\n[OK] ... guardado: {target_path}")`
- **Patrón:** 2
- **Problema:** el éxito se anuncia, pero no se informa qué se guardó (proveedores/modelos) ni que se sobrescribió un archivo previo si existía.
- **Que ve el usuario hoy:** `[OK] JSON guardado: {ruta}`
- **Corrección mínima sugerida:** ampliar el texto reutilizando `BUFFER`: `[OK] JSON guardado: {ruta} ({n} proveedor(es), {m} modelo(s)).` Sin tocar la lógica de escritura.

---

- **Ubicación:** `list_remote_models()` — `ctx = ssl._create_unverified_context()` (aplicado también en `test_single_model()`)
- **Patrón:** 1
- **Problema:** la verificación TLS se desactiva por defecto y el usuario nunca lo sabe; si un proxy corporativo rompe la conexión, el síntoma será `[FAIL]` sin pista.
- **Que ve el usuario hoy:** `[FAIL]` genérico.
- **Corrección mínima sugerida:** añadir una línea una sola vez al inicio de `scan_and_test()`: `[i] Verificación TLS desactivada (modo compatible).` Solo texto informativo; no cambiar la política TLS.

---

## Observaciones sobre evidencia faltante

- No se entregaron **logs de ejecución**, por lo que no puedo confirmar cuáles de estos mensajes se ven en la práctica ni con qué frecuencia. Los hallazgos se basan en el código.
- El material **no incluye** pantallas fuera de esta CLI (web, app móvil), así que los patrones 2 y 4 quedan cubiertos solo para la CLI.
- `PROVIDERS` define `api_patterns: []` para DeepSeek, Qwen y Mistral — no es un bug, pero sí genera el hueco de información del hallazgo #10; conviene confirmar con el equipo de producto si es intencional.