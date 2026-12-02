# Umbral — Banco de trabajo de auditoría de intuición

Este banco audita un proyecto en 4 estaciones encadenadas, sin necesidad de usuarios reales:

- **E1 — Código/Logs**: busca mensajes de error técnicos, éxito sin retroalimentación, validaciones que solo marcan en rojo, estados vacíos sin guía.
- **E2 — Pantallas**: audita capturas con 4 heurísticas de intuición.
- **E3 — Recorrido cognitivo**: simula un usuario novato paso a paso sobre una tarea principal.
- **E4 — Consolidación**: fusiona E1+E2+E3 en un plan de cambios mínimos priorizado.

## Cómo se ejecuta
1. Rellenar 00_proyecto/ficha_proyecto.md y tareas_principales.md.
2. Poner material en 02_material/.
3. Abrir un hilo de IA nuevo por estación: pegar el prompt P de 01_prompts/, pegar el material, pedir el prompt de informe.
4. Guardar la salida en 03_informes/E{n}_informe.md.
5. Anotar la sesión en 04_sesiones/.
6. Al final, E4 produce el plan en 03_informes/E4_plan_cambios.md.

## Regla de oro
Cada estación es un hilo de IA nuevo. No mezclar estaciones en el mismo hilo.
