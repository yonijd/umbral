# INFORME E1 — DIAGNÓSTICO DE CÓDIGO/LOGS

## Resumen
Se identificaron 15 hallazgos en el código de `Apitester-Gemini-Fix.py` (aplicación CLI). El patrón dominante es el **1 (mensajes de error orientados al desarrollador)**, con 6 hallazgos, seguido de cerca por el **4 (estados vacíos sin guía)**, con 5. Los patrones 2 (éxito sin retroalimentación) y 3 (validación que solo marca en rojo) aportan 2 cada uno. Predominan los mensajes crudos de excepción y los estados "vacío/FAIL" sin siguiente paso, lo que deja al usuario nuevo sin saber qué hacer tras un fallo.

## Hallazgos priorizados
| # | Ubicación | Patrón | Problema | Qué ve el usuario | Corrección mínima | Gravedad |
|---|---|---|---|---|---|---|
| 1 | `test_single_model()` — `print("[DEBUG] Error crudo: {e}")` | 1 | Errores de red/API en crudo, sin explicación ni acción | `[DEBUG] Error crudo: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ...>` | Anteponer línea llana: `[!] No se pudo validar la key (key inválida, sin cuota o sin conexión).` | Alta |
| 2 | `main()` — `except Exception as e: print(f"[!] Error: {str(e)}")` | 1 | Vuelca texto crudo de excepción sin orientación | `[!] Error: 'NoneType' object has no attribute 'strip'` | Anteponer `[!] Ocurrió un error inesperado. Revise los datos ingresados.` | Alta |
| 3 | `test_single_model()` — `[FAIL]` en `scan_and_test()` | 1 | FAIL sin motivo; el usuario adivina la causa | `[3/12] Probando: gemini-2.5-flash... [FAIL]` | Etiqueta corta: `[FAIL: 401]`, `[FAIL: timeout]`, `[FAIL: sin respuesta]` | Alta |
| 4 | `list_remote_models()` — `except Exception: return []` | 1 | Fallo silenciado; nunca se sabe que la petición falló | Nada (error tragado) | Imprimir `[!] No se pudo consultar el catálogo de modelos.` en el `except` | Alta |
| 5 | `scan_and_test()` — fallback a `default_model` sin aviso | 4 | Catálogo vacío por fallo se trata como normal | `[>] Se encontraron 1 modelos. Probando cada uno...` | Avisar: `[!] Catálogo no disponible; se probará solo el modelo por defecto (<modelo>).` | Media |
| 6 | `mode_scan_file()` — `[!] No se encontraron API keys en el archivo.` | 4 | No explica formato esperado ni qué revisar | `[!] No se encontraron API keys en el archivo.` | Añadir: `Verifique "apiKey" (JSON) o "apiKey:" en "models" (YAML).` | Media |
| 7 | `mode_scan_file()` — `[!] Proveedor '{prov_id}' no soportado` | 1 | No lista proveedores válidos ni cómo corregir | `[!] Proveedor 'google' no soportado, omitiendo.` | Añadir lista de IDs soportados | Media |
| 8 | `mode_scan_file()` / `mode_individual_api_key()` — `[FAIL] No se encontraron modelos válidos...` | 1 | No distingue key inválida, sin cuota o catálogo caído | `[FAIL] No se encontraron modelos válidos para Google Gemini.` | Añadir causas probables y qué verificar | Media |
| 9 | `main()` opción 3 — `[!] Buffer vacío. No hay nada que guardar.` | 4 | Estado vacío sin primer paso | `[!] Buffer vacío. No hay nada que guardar.` | Añadir: `Use opción 1 (escanear) o 2 (probar key).` | Media |
| 10 | `show_buffer_summary()` — `[BUFFER] Vacío...` | 4 | Informa vacío sin orientar el flujo | `[BUFFER] Vacío. Aún no hay keys validadas.` | Añadir: `Comience con la opción 1 o 2 del menú.` | Media |
| 11 | `mode_scan_file()` — `except ValueError: print("[!] Entrada inválida.")` | 3 | Validación que solo marca en rojo | `[!] Entrada inválida.` | Cambiar a: `[!] Ingrese un número entre 1 y <N>.` | Media |
| 12 | `mode_individual_api_key()` — `[!] API key no puede estar vacía.` | 3 | No explica formato esperado ni cómo salir | `[!] API key no puede estar vacía.` | Ampliar: `Péguela completa o escriba 'v' para volver.` | Baja |
| 13 | `save_buffer_to_*()` — fallo de escritura no manejado | 2 | Éxito con feedback, pero fallo cae al genérico "Error: ..." | `[!] Error: [Errno 13] Permission denied: '.../compiled_valid_keys.json'` | Mensaje propio: `[!] No se pudo guardar. Verifique permisos en "out".` | Media |
| 14 | `main()` opción 5 — salir sin guardar | 2 | No advierte pérdida de datos del buffer | `[*] Saliendo...` | Añadir: `[*] Saliendo sin guardar. El buffer se perderá.` | Baja |
| 15 | `save_buffer_to_yaml()` — `apiKey: {key}` sin comillas | 2 | Reporta `[OK]` aunque el YAML pueda quedar inválido | `[OK] YAML guardado: .../compiled_valid_keys.yaml` | Comillar el valor: `apiKey: "{key}"` | Baja |

## Para la siguiente estación (E2)
E2 debería revisar **visualmente** estos flujos, que en E1 solo se infirieron desde el código:

- **Flujo de prueba de key individual** (opción 2): cómo se percibe la secuencia `[>] Conectando` → `[i/N] Probando` → `[OK]/[FAIL]`, y si el usuario entiende el progreso cuando hay muchos modelos.
- **Pantalla/menú principal y resumen de buffer**: si el estado vacío (`[BUFFER] Vacío`) guía al primer paso en la práctica.
- **Flujo de escaneo de archivo** (opción 1): selección de archivo, mensajes de "no encontrado / no soportado / sin keys".
- **Flujo de guardado** (opción 3 y salida con confirmación): claridad de las opciones JSON/YAML/TXT/TODOS y advertencia de pérdida al salir sin guardar.
- **Salida de errores**: verificar en terminal real (Windows/Linux, con y sin UTF-8) cómo se ven los `[DEBUG]` crudos y si saturan la pantalla.

## Preguntas abiertas
- ¿El producto tiene interfaz gráfica o solo CLI? El material solo muestra consola; no se puede evaluar patrones 1–4 en UI gráfica.
- ¿Existen logs de ejecución reales (archivos `.log`, capturas de terminal) para confirmar la frecuencia y el aspecto real de los mensajes crudos?
- ¿El usuario objetivo es técnico (desarrollador) o no técnico? Esto cambia la gravedad de los mensajes tipo `[DEBUG]`.
- ¿Se espera que el script sea usado por usuarios nuevos sin documentación? No hay README ni ayuda contextual en el código.
- ¿Cómo se comporta el script en Windows con `chcp 65001` fallido o terminal sin UTF-8? El código lo intenta pero no verifica resultado.
- ¿Hay requisito de que los archivos de salida (`out/*.json|yaml|txt`) sean válidos para otra herramienta? Determinaría la gravedad del hallazgo 15.