# Que es Umbral

Umbral es un metodo en construccion para auditar la intuicion de un producto de software. Pretende encontrar los lugares donde el producto deja al usuario sin informacion: mensajes de error que no explican nada, operaciones exitosas que no confirman nada, formularios que solo marcan en rojo, estados vacios que no guian.

No busca bugs, problemas de seguridad ni cuellos de botella de rendimiento. Busca la brecha entre lo que el producto hace y lo que el usuario entiende que hace.

## Las 4 estaciones

| Estacion | Que analiza | Entrada | Salida |
|---|---|---|---|
| E1 | Codigo y logs | Mensajes de error, validaciones, respuestas de API, estados vacios | Informe E1 |
| E2 | Pantallas | Capturas + Informe E1 | Informe E2 |
| E3 | Recorrido cognitivo | Tarea principal + E1/E2 | Informe E3 |
| E4 | Consolidacion | E1+E2+E3 | Plan de cambios minimos |

## Regla de oro

Un hilo de IA nuevo por estacion. Los informes se encadenan: E1 alimenta a E2, E2 alimenta a E3, y E4 fusiona los tres.

## Estado

v0.1.0. Proyecto de pruebas. Ver README principal para lo que esta probado y lo que falta.
