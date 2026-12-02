Aquí tienes la evaluación P3 para la pantalla única (Menú Principal), cruzada con el Informe E1.

### Pantalla: CLI — "MENÚ PRINCIPAL" (Buffer vacío)

- **Ubicación:** Cabecera — estado del buffer (`[BUFFER] Vacío. Aún no hay keys validadas.`)
- **Heurística violada:** 4 (Reconocimiento vs recuerdo)
- **Problema:** El estado vacío no indica cuál de las opciones inicia el flujo de trabajo; el usuario nuevo debe adivinar entre "1. Escanear archivo" y "2. Probar API key individual".
- **Gravedad:** Baja
- **Corrección mínima:** Añadir a continuación: `Sugerencia: usa 1 para escanear un archivo o 2 para una API key individual.` → **ya cubierto en E1 (#15)**. No se repite como hallazgo nuevo.

- **Ubicación:** Menú — opción `3. Guardar buffer (JSON / YAML / TXT)`
- **Heurística violada:** 3 (Prevención de errores)
- **Problema:** La opción se muestra habilitada aunque el buffer está vacío, lo que invita a un error o a una acción sin efecto; no hay señal visual de indisponibilidad.
- **Gravedad:** Media
- **Corrección mínima:** Añadir al lado: `(buffer vacío — se guardaría 0 proveedor)` o `(sin datos)` cuando el buffer esté vacío.

- **Ubicación:** Menú — opción `4. Limpiar buffer`
- **Heurística violada:** 3 (Prevención de errores)
- **Problema:** Se ofrece una acción destructiva sin confirmación previa ni advertencia de que no hay nada que limpiar (buffer vacío), y no se anticipa la pérdida.
- **Gravedad:** Media
- **Corrección mínima:** Mostrar `(buffer vacío)` junto a la opción y, si tiene datos, confirmación inline: `¿Limpiar N proveedor(es)? [s/n]`. Nota: el **aviso de pérdida** tras limpiar ya está cubierto en **E1 (#8)**; el problema P3 aquí es la **prevención previa**, que E1 no cubre.

- **Ubicación:** Menú — título y cabecera (`APITESTER CENTRAL CLOUD v4.0.0 - BUFFER MODE`)
- **Heurística violada:** 2 (Coincidencia sistema/mundo real)
- **Problema:** "BUFFER MODE" y "buffer" son jerga técnica para un usuario no desarrollador; el menú no explica qué es el buffer en lenguaje de usuario.
- **Gravedad:** Baja
- **Corrección mínima:** Sustituir por `- MODO ACUMULADOR` o añadir una línea: `(Buffer = resultados pendientes de guardar)`.

- **Ubicación:** Instrucción de entrada — `Seleccione [1-5]:`
- **Heurística violada:** 1 (Visibilidad del estado del sistema)
- **Problema:** El prompt no refleja un estado de error ni de espera; tras pulsar Enter con un valor inválido, la pantalla no muestra qué se esperaba (número en rango) — el usuario solo ve el cursor de nuevo.
- **Gravedad:** Media
- **Corrección mínima:** Dejar el prompt visible y añadir tras entrada inválida: `Entrada inválida. Ingresa un número del 1 al 5.` → **ya cubierto en E1 (#11)** para el flujo de entrada; aquí solo se señala que el prompt en sí no expone el estado. No se duplica como hallazgo.

---

**Notas de alcance**
- **No evaluable en esta captura:** mensajes de `[FAIL]`, aviso TLS, fallback de modelo, guardado real y errores de archivo — corresponden a pantallas posteriores (no visibles aquí). E1 ya los cubre en su mayoría; se evaluarán si aportas esas capturas.
- **Restricción de E1 respetada:** no se repiten los hallazgos #8, #11 ni #15; se indican como "ya cubierto en E1".

**Resumen P3 de esta pantalla:** 3 problemas nuevos (2 medios, 1 bajo) + 1 medio parcialmente relacionado con E1 (prevención vs reporte). ¿Me pasas las capturas de las pantallas de escaneo, guardado y limpieza para completar el flujo?