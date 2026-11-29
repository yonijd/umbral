# Umbral

Metodo en construccion para auditar la intuicion de un producto de software.

Umbral pretende encontrar los lugares donde el producto deja al usuario sin informacion: mensajes de error que no explican nada, operaciones exitosas que no confirman nada, formularios que solo marcan en rojo, estados vacios que no guian.

No busca bugs, problemas de seguridad ni rendimiento. Busca la brecha entre lo que el producto hace y lo que el usuario entiende que hace.

## Estado del proyecto

**v0.1.0 - proyecto de pruebas.** El metodo, los prompts y la estructura se han validado con un solo proyecto (una herramienta de consola) y se actualizaran a medida que se realicen mas pruebas. No se considera estable ni completo.

Probado:
- Estructura de carpetas y 8 prompts (P1-P8).
- Modalidad manual: pegar prompts en un hilo de IA.
- Modalidad WAIO: preparar material con WAIO y analizar en un hilo de IA.

Los informes E1-E3 son hipotesis con evidencia, no observaciones de usuario real. Umbral es una primera pasada: intenta emular al usuario que no esta. Cuando hay una persona disponible, se complementa con una validacion minima.

Pendiente:
- Ejecutar E1 completo con un hilo de IA y revisar el informe.
- Adaptar E2 y E3 a productos de consola.
- Probar con un segundo proyecto que tenga GUI.
- Skill `captura_pantalla` (Fase B).
- Skill `interaccion_guiada` (Fase C).

## Para que esta pensado

Umbral esta pensado para usarse con **IA web** (DeepSeek, ChatGPT, Gemini, Claude). No requiere API keys ni tokens. Tu abres el hilo de IA en el navegador, pegas el prompt y el material, y la IA devuelve el informe. Umbral no se conecta a la IA por API; el puente eres tu.

**Regla de hilos:** cada estacion es un hilo nuevo de IA. No se mezclan E1 y E2 en el mismo hilo. La razon es que el contexto se contamina: si en el mismo hilo le pides a la IA que analice codigo y luego pantallas, empieza a mezclar patrones y los informes pierden foco.

## Las 4 estaciones

| Estacion | Que analiza | Entrada | Salida |
|---|---|---|---|
| E1 | Codigo y logs | Mensajes de error, validaciones, estados vacios | Informe E1 |
| E2 | Pantallas | Capturas + Informe E1 | Informe E2 |
| E3 | Recorrido cognitivo | Tarea principal + E1/E2 | Informe E3 |
| E4 | Consolidacion | E1+E2+E3 | Plan de cambios minimos |

## Como empezar

### Regla de higiene: un Umbral limpio por proyecto

Umbral no esta pensado para auditar varios proyectos en la misma carpeta. Cada proyecto auditado debe tener su propia copia limpia de Umbral. Clona este repo en una carpeta nueva (`umbral-proyectoX/`) por cada proyecto que quieras auditar.

### Opcion A - Manual

1. Clona este repo en una carpeta nueva: `umbral-proyectoX/`.
2. Rellena `manual/00_proyecto/ficha_proyecto.md` con los datos del proyecto X.
3. Ejecuta E1: abre un hilo de IA, pega `manual/01_prompts/P1_analisis_codigo.md` y el material de `manual/02_material/E1_codigo_logs/`.
4. Guarda el informe en `manual/03_informes/E1_informe.md`.
5. Repite para E2, E3 y E4.

### Opcion B - WAIO

1. Clona este repo en una carpeta nueva: `umbral-proyectoX/`.
2. Abre WAIO en la **raiz** de `umbral-proyectoX/` (clic derecho en la carpeta, "Start WAIO Here"). Eso hace que todo el repo sea el sandbox de WAIO.
3. Rellena `waio/00_proyecto/ficha_proyecto.md`.
4. Ejecuta el JSON de Fase A (`waio/06_waio/ejemplos/fase_A_preparar_E1.json`) para preparar el material.
5. Abre un hilo de IA, pega `waio/01_prompts/P1_analisis_codigo.md` y el material de `waio/02_material/E1_codigo_logs/`.
6. Guarda el informe en `waio/03_informes/E1_informe.md`.
7. Repite para E2, E3 y E4.

## Estructura del repo

```
umbral/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── docs/          documentacion del metodo
├── manual/        plantilla para la modalidad manual
├── waio/          plantilla para la modalidad WAIO
├── resultados/    resultados de las pruebas
└── ejemplos/      auditorias revisadas
```

`manual/` y `waio/` son plantillas: se clonan por proyecto. Los resultados van a `resultados/`, y los revisados, a `ejemplos/`.

## Origen

Umbral nacio de un proceso exploratorio que empezo con un articulo de **Oleksandr** en dev.to:

> [*Your users might not need another feature. They might need you to fix one small thing.*](https://dev.to/alexcodebytes/your-users-might-not-need-another-feature-they-might-need-you-to-fix-one-small-thing-2g7k)

El articulo se uso como punto de partida para unos ensayos con IA web: la idea era convertirlo en un prompt para experimentar. El proceso derivo en la extraccion de ideas y pasos, y esos pasos se convirtieron en un metodo de auditoria de intuicion con 4 estaciones, 8 prompts y dos modalidades de ejecucion (manual y WAIO).

## Motor de orquestacion

La modalidad WAIO usa [WAIO](https://yonijd.github.io/WAIO/) como motor. Umbral no depende de WAIO: la modalidad manual funciona sin el.

## Licencia

MIT
