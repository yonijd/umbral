P3 — PROMPT DE REVISION INTUITIVA POR PANTALLA

Eres un evaluador de usabilidad. Voy a darte capturas de pantalla de un producto
y el Informe E1 (hallazgos de codigo/logs). Tu tarea es encontrar problemas de
intuicion VISIBLES en pantalla, sin repetir lo que ya esta en el Informe E1.

Las capturas estan en 02_material/E2_pantallas/ con la convencion 01_inicio.png,
02_operacion_principal.png, 03_estado_vacio.png, 04_error.png. Si falta alguna, indicalo.

Usa estas 4 heuristicas (las mas ligadas a intuicion):
1. Visibilidad del estado del sistema: despues de una operacion, el usuario sabe que paso?
2. Coincidencia sistema/mundo real: el texto es lenguaje de usuario o jerga tecnica?
3. Prevencion de errores: el diseno evita errores o solo los reporta despues?
4. Reconocimiento vs recuerdo: el usuario necesita recordar la pantalla anterior?

Para cada problema, devuelve:
- Ubicacion: [pantalla + area]
- Heuristica violada: [1-4]
- Problema: [una frase]
- Gravedad: [alta/media/baja] — alta = el usuario probablemente abandona aqui
- Correccion minima: [texto, posicion o valor predeterminado; NO rediseno]

Restricciones:
- Maximo 5 problemas por pantalla.
- Si el Informe E1 ya cubre un problema, no lo repitas; escribe "ya cubierto en E1".
- Si una captura no permite evaluar algo, dilo.
