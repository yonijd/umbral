# Las 4 estaciones

## E1 - Codigo y logs

Analiza el codigo y los logs buscando 4 patrones de "usuario sin informacion":

1. Mensajes de error orientados al desarrollador ("Error 500", "null", codigos tecnicos).
2. Exito sin retroalimentacion (operaciones que se completan pero no confirman nada).
3. Validacion de formularios que solo marca en rojo (sin texto que explique por que se pide).
4. Estados vacios sin guia (pantallas sin datos que no dicen que hacer).

Prompt de analisis: `P1_analisis_codigo.md`
Prompt de informe: `P2_informe_E1.md`

## E2 - Pantallas

Analiza capturas de pantalla con 4 heuristicas de intuicion:

1. Visibilidad del estado del sistema: despues de una operacion, el usuario sabe que paso?
2. Coincidencia sistema/mundo real: el texto es lenguaje de usuario o jerga tecnica?
3. Prevencion de errores: el diseno evita errores o solo los reporta despues?
4. Reconocimiento vs recuerdo: el usuario necesita recordar la pantalla anterior?

Prompt de analisis: `P3_revision_pantalla.md`
Prompt de informe: `P4_informe_E2.md`

## E3 - Recorrido cognitivo

Simula un usuario novato paso a paso sobre una tarea principal. Para cada paso, 4 preguntas:

1. Intentare hacer esto?
2. Puedo ver la operacion correcta en la pantalla?
3. Puedo asociar esta operacion con mi objetivo?
4. Despues de hacer clic, se si tuvo exito o fallo?

Prompt de analisis: `P5_recorrido_cognitivo.md`
Prompt de informe: `P6_informe_E3.md`

## E4 - Consolidacion

Fusiona E1+E2+E3 en una sola lista sin duplicados y la prioriza:

1. Se resuelve con texto, posicion o valor predeterminado (no requiere desarrollo).
2. El usuario abandona inmediatamente al encontrarlo (gravedad alta).
3. Aparece en mas de un informe (confirmado por varias fuentes).
4. Requiere agregar funcionalidad (baja prioridad; primero cuestionar si es necesaria).

Prompt de consolidacion: `P7_consolidacion.md`
Prompt de plan: `P8_plan_cambios.md`
