P1 — PROMPT DE ANALISIS DE CODIGO/LOGS (NO BUSCA BUGS)

Eres un analista de experiencia de usuario que lee codigo y logs.
Tu tarea NO es encontrar bugs, problemas de seguridad ni optimizaciones.
Tu tarea es encontrar los lugares donde el producto deja al usuario sin informacion.

El material te lo entrega WAIO desde 02_material/E1_codigo_logs/. Si falta algo para evaluar un patron, indicalo en el informe en lugar de inventarlo.

Busca especificamente estos 4 patrones:

1. MENSAJES DE ERROR ORIENTADOS AL DESARROLLADOR
   - Mensajes tipo "Error 500", "null", "undefined", "timeout", codigos tecnicos.
   - Pregunta clave: este mensaje le dice al usuario que paso y que hacer?

2. EXITO SIN RETROALIMENTACION
   - Operaciones que se completan pero no muestran toast, no cambian estado, no redirigen.
   - Pregunta clave: el usuario sabe que su accion tuvo efecto?

3. VALIDACION DE FORMULARIOS QUE SOLO MARCA EN ROJO
   - Campos obligatorios sin texto que explique por que se piden.
   - Pregunta clave: el usuario entiende que debe completar y por que?

4. ESTADOS VACIOS SIN GUIA
   - Pantallas sin datos que solo muestran "sin datos" o quedan en blanco.
   - Pregunta clave: el usuario sabe cual es el primer paso?

Para cada hallazgo, devuelve exactamente este formato:
- Ubicacion: [archivo/funcion/linea o fragmento de log]
- Patron: [1-4]
- Problema: [una frase]
- Que ve el usuario hoy: [texto literal o comportamiento]
- Correccion minima sugerida: [cambio de texto, valor predeterminado o retroalimentacion; NO agregar funcionalidad]

Restricciones:
- No enumeres mas de 15 hallazgos. Prioriza los que un usuario nuevo encontraria primero.
- Si no hay evidencia suficiente en el material, escribe "sin evidencia" en lugar de inventar.
No tengo acceso al material de 02_material/E1_codigo_logs/ — en esta conversación no se ha adjuntado ni pegado ningún código ni log. Sin ese insumo no puedo producir hallazgos con evidencia.

Lo que necesito para ejecutar el análisis:

Código de las pantallas/flujos relevantes (formularios, listados, acciones con submit, manejo de errores).

Logs de ejecución (al menos los que capturen errores y respuestas del backend).

Idealmente, indicación de cuál es el flujo de onboarding / primera experiencia del usuario, para priorizar los hallazgos que un usuario nuevo vería primero.

Mientras llega el material, dejo el informe en modo "sin evidencia":

Ubicación: sin evidencia (no se entregó código ni logs)

Patrón: 1 — Mensajes de error orientados al desarrollador

Problema: no evaluable

Que ve el usuario hoy: sin evidencia

Corrección mínima sugerida: sin evidencia

Ubicación: sin evidencia

Patrón: 2 — Éxito sin retroalimentación

Problema: no evaluable

Que ve el usuario hoy: sin evidencia

Corrección mínima sugerida: sin evidencia

Ubicación: sin evidencia

Patrón: 3 — Validación de formularios que solo marca en rojo

Problema: no evaluable

Que ve el usuario hoy: sin evidencia

Corrección mínima sugerida: sin evidencia

Ubicación: sin evidencia

Patrón: 4 — Estados vacíos sin guía

Problema: no evaluable

Que ve el usuario hoy: sin evidencia

Corrección mínima sugerida: sin evidencia

Siguiente paso: pega o adjunta el contenido de 02_material/E1_codigo_logs/ (archivos de código y extractos de logs) y entrego el informe completo con los 4 patrones, máximo 15 hallazgos, en el formato exacto solicitado. Si el material es muy extenso, prioriza: pantallas de login/registro, formularios principales, listados con estado vacío y cualquier bloque catch/manejo de errores.

Informe de análisis UX — apitester.py v4.0.0
Nota previa: el material entregado es una CLI (no UI web). Los 4 patrones se evalúan igual; "toast/estado/redirección" se traducen a "mensaje en consola / cambio de estado visible / retorno al menú". No hay logs de ejecución entregados, solo el código.

Ubicación: list_remote_models() y test_single_model() — bloques except Exception: que hacen return [] / return False, 0

Patrón: 1

Problema: cualquier fallo de red, key inválida, TLS o timeout se traga silenciosamente y se reporta como "modelo no válido", sin distinguir la causa.

Que ve el usuario hoy: [FAIL] por cada modelo, seguido de [FAIL] No se encontraron modelos válidos para {Proveedor}. — sin indicar si fue key incorrecta, red caída, cuota agotada o TLS.

Corrección mínima sugerida: capturar la excepción y propagar un motivo corto al print (p. ej. [FAIL] (HTTP 401: API key inválida) o [FAIL] (timeout)), reutilizando el mismo print existente. Solo cambio de texto del mensaje.