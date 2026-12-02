# Ficha de proyecto — APITester

## Proyecto auditado
- Repo: https://github.com/yonijd/apitester
- Archivo auditado: `apitester.py`
- Versión auditada: __version__ = "4.0.0"

## Qué es
Herramienta de consola en Python para validar masivamente API keys de servicios de IA (Gemini, OpenAI, Anthropic, Groq, OpenRouter, NVIDIA, Together, SiliconFlow, Cohere, Mistral, DeepSeek, Qwen). Detecta el proveedor por patrón de key, prueba todos los modelos remotos y exporta los válidos a JSON/YAML/TXT.

## Usuario objetivo
Persona técnica media que tiene varias API keys de IA y quiere saber cuáles funcionan, sin instalar dependencias ni escribir código para probarlas. Sabe qué es una API key; no necesariamente sabe qué es un modelo remoto o un timeout.

## Stack
- Python 3.7+ (biblioteca estándar, sin dependencias externas)
- Consola interactiva con menús de texto (no GUI)
- Entrada por input(), salida por print()
- Archivos de salida en out/ (JSON, YAML, TXT)
- Instalación vía menú contextual de Windows (registro HKCU)

## Tareas principales a auditar
1. Probar una API key individual (opción 2 del menú)
2. Escanear un archivo JSON/YAML con varias keys (opción 1 del menú)
3. Guardar resultados en out/ (opción 3 del menú)

## Qué NO se audita en esta ronda
- Seguridad del manejo de keys (el README ya advierte; no es el foco de Umbral)
- Rendimiento de las peticiones HTTP
- Bugs funcionales de detección de proveedor
(esta ronda es solo intuición de uso en consola)

## Nota sobre el tipo de producto
Es una herramienta de consola, no una GUI. E2 y E3 tendrán que adaptarse: no hay pantallas que capturar, hay salida de texto. El banco debe funcionar también con este tipo de producto.