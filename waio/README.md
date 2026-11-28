# waioumbral — Banco de auditoria de intuicion ejecutado con WAIO

Version ejecutable del banco Umbral. WAIO prepara material y archiva; la IA analiza en hilos separados.

## Estructura
- 00_proyecto/ contexto del proyecto auditado
- 01_prompts/ los 8 prompts P1-P8, adaptados para WAIO
- 02_material/ entradas crudas por estacion (E1, E2, E3)
- 03_informes/ salidas encadenadas (E1 a E4)
- 04_sesiones/ diario de cada ejecucion
- 05_avanzado/ etapa futura con usuarios reales
- 06_waio/ sysprompt, ejemplos de fase y skills de referencia

## Flujo
1. Rellenar 00_proyecto/ficha_proyecto.md y tareas_principales.md
2. Ejecutar JSON de Fase A para preparar E1 (WAIO copia y recorta material)
3. Abrir hilo de IA nuevo: pegar P1 + material de E1_codigo_logs/ + pedir P2
4. Guardar salida en 03_informes/E1_informe.md
5. Anotar en 04_sesiones/YYYY-MM-DD_E1.md
6. Repetir para E2 y E3
7. Ejecutar E4 (P7+P8) y guardar plan en 03_informes/E4_plan_cambios.md

## Regla de oro
WAIO orquesta y archiva. La IA analiza. Un hilo de IA por estacion. Rutas absolutas siempre.

## Primer paso de cualquier JSON
{"comando": "estado"} y luego listia absoluto de la raiz para confirmar workdir.
