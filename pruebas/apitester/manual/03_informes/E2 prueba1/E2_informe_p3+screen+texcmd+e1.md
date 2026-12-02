Perfecto, con el Informe E1 ya puedo aplicar la restricción de **no repetir** lo que E1 cubre. Reviso mis 4 hallazgos previos contra E1 y filtro.

---

### Contraste de mis hallazgos vs. E1

| Mi hallazgo previo | ¿Está en E1? | Decisión |
|---|---|---|
| 1. Título de ventana `C:\Windows\py.exe` | **No** (E1 es solo código, no ventana) | **Se mantiene** |
| 2. Estado `[BUFFER]` sin contador | **Sí, #15** (estado vacío sin próximo paso) — E1 pide añadir guía de opción 1/2; yo pedía contador | **Parcial.** E1 cubre el "próximo paso", pero **no el contador**. Lo reformulo para no duplicar: solo el contador, y marco que la guía ya está en E1. |
| 3. Opciones 3/4 siempre activas sin estado | **No** (E1 #8 habla de *después* de limpiar, no de indicar estado *antes*) | **Se mantiene** |
| 4. Opción 3 sin indicar cómo se elige formato | **No** (E1 #12 habla del mensaje *después* de guardar) | **Se mantiene** |
| 5. Entrada inválida | **Sí, #11** (`[!] Entrada inválida.` sin rango) | **Eliminado** — ya cubierto en E1 |

---

### Lista final ajustada (solo pantalla "Menú Principal", sin duplicar E1)

**1. Ubicación:** Barra de título de la ventana.
- **Heurística violada:** 2 (Coincidencia sistema/mundo real).
- **Problema:** Muestra la ruta del intérprete (`C:\Windows\py.exe`) en lugar del nombre de la app.
- **Gravedad:** Media.
- **Corrección mínima:** Título de ventana = `APITESTER CENTRAL CLOUD v4.0.0`.

**2. Ubicación:** Área `[BUFFER]` (línea de estado).
- **Heurística violada:** 1 (Visibilidad del estado del sistema).
- **Problema:** No indica cuántas keys hay en total/validadas; el usuario que vuelve tras un escaneo no sabe qué acumuló. *(La falta de próximo paso ya cubierta en E1 #15; esto es solo el contador).*
- **Gravedad:** Baja.
- **Corrección mínima:** `[BUFFER] Vacío (0 keys en total, 0 validadas)`.

**3. Ubicación:** Opciones 3 y 4 del Menú Principal.
- **Heurística violada:** 4 (Reconocimiento vs recuerdo).
- **Problema:** Están siempre disponibles y el usuario debe recordar si el buffer tiene contenido para saber si aplican.
- **Gravedad:** Media.
- **Corrección mínima:** Añadir estado al lado: `3. Guardar buffer (0 keys)` / `4. Limpiar buffer (vacío)`.

**4. Ubicación:** Opción 3 del Menú Principal.
- **Heurística violada:** 2 (Coincidencia sistema/mundo real).
- **Problema:** No se indica cómo se elige el formato JSON/YAML/TXT (¿se pregunta después? ¿se guarda en los tres?).
- **Gravedad:** Baja.
- **Corrección mínima:** `3. Guardar buffer (elegir formato: JSON / YAML / TXT)`.

**5. Ubicación:** Bloque de cabecera (líneas `[*]` bajo el título).
- **Heurística violada:** 1 (Visibilidad del estado del sistema).
- **Problema:** El aviso de "Modo buffer activado" es informativo, pero no refleja el estado actual (vacío) ni la política TLS que E1 #3 señala como invisible. **Ojo:** E1 #3 ya cubre el aviso de TLS. → **No lo incluyo** para no duplicar.

**Resultado: 4 problemas visibles, ninguno duplicado de E1.**

---

### No evaluable con esta captura estática (declarado explícitamente)
- **Comportamiento ante entrada inválida** (letra, número fuera de rango): ya cubierto en E1 #11, y además no es visible en captura.
- **Feedback tras acción** (colores, mensajes de éxito/error, resumen de `[FAIL]`): E1 #1, #2, #3, #4, #8, #9, #12 lo cubren; no evaluable visualmente aquí.
- **Confirmación de pérdida al salir sin guardar** (E1 #9): no visible en esta pantalla inicial.

---

### Nota sobre la captura vs. el texto
La captura muestra la barra de título del sistema operativo (`C:\Windows\py.exe`); el texto pegado **no incluye esa barra** porque es de la consola, no del contenido. Por eso mi hallazgo #1 depende de la captura, no del texto. Si esa barra desaparece al empaquetar como `.exe`, el hallazgo se cae. ¿Quieres que lo marque como "condicional a empaquetado"?