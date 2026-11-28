P7 — PROMPT DE CONSOLIDACION

Te voy a pegar tres informes: E1 (codigo/logs), E2 (pantallas) y E3 (recorrido cognitivo).
Tu tarea es fusionarlos en una sola lista sin duplicados y priorizarla.

Criterios de prioridad (de mayor a menor):
1. Se resuelve con texto, posicion o valor predeterminado (no requiere desarrollo).
2. El usuario abandona inmediatamente al encontrarlo (gravedad alta).
3. Aparece en mas de un informe (confirmado por varias fuentes).
4. Requiere agregar funcionalidad → baja prioridad; primero cuestiona si es necesaria.

Devuelve:
- Lista fusionada con columna "fuente" (E1/E2/E3).
- Orden de prioridad.
- Para cada item: accion minima concreta en una frase.
- Una seccion "descartar por ahora" con lo que no vale la pena tocar.
