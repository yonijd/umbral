#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import time
import ssl
import urllib.request
import urllib.error
import socket
import re
from datetime import datetime
from typing import Dict, List, Tuple, Optional

__version__ = "4.0.0"
LOG_PREFIX = "apitester"

# ==============================================================================
# VACUNA DE RED - IPv6 FIX
# ==============================================================================
try:
    socket._orig_getaddrinfo = socket.getaddrinfo
    socket.getaddrinfo = lambda *args, **kwargs: [
        x for x in socket._orig_getaddrinfo(*args, **kwargs) if x[0] == socket.AF_INET
    ]
except Exception:
    pass

# ==============================================================================
# CONFIGURACIÓN DE PROVEEDORES
# ==============================================================================
PROVIDERS = {
    "gemini": {
        "name": "Google Gemini",
        "api_patterns": [r"^AIza", r"^[A-Za-z0-9]{39}$"],
        "free_tier": True,
        "base_url": "https://generativelanguage.googleapis.com/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/models/{model}:generateContent",
        "test_method": "POST",
        "headers": lambda key: {
            "Content-Type": "application/json",
            "x-goog-api-key": key
        },
        "build_payload": lambda model, key: {
            "contents": [{"parts": [{"text": "Responde solo OK"}]}],
            "generationConfig": {"maxOutputTokens": 2, "temperature": 0.0}
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "gemini-2.5-flash"
    },
    "openrouter": {
        "name": "OpenRouter",
        "api_patterns": [r"^sk-or-v1-"],
        "free_tier": True,
        "base_url": "https://openrouter.ai/api/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "openai/gpt-oss-120b:free"
    },
    "groq": {
        "name": "Groq",
        "api_patterns": [r"^gsk_"],
        "free_tier": True,
        "base_url": "https://api.groq.com/openai/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "mixtral-8x7b-32768"
    },
    "openai": {
        "name": "OpenAI",
        "api_patterns": [r"^sk-proj-", r"^sk-[A-Za-z0-9]{48}$"],
        "free_tier": False,
        "base_url": "https://api.openai.com/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "gpt-3.5-turbo"
    },
    "anthropic": {
        "name": "Anthropic Claude",
        "api_patterns": [r"^sk-ant-api"],
        "free_tier": False,
        "base_url": "https://api.anthropic.com/v1",
        "models_endpoint": None,
        "test_endpoint": "/messages",
        "test_method": "POST",
        "headers": lambda key: {
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "claude-3-haiku-20240307"
    },
    "nvidia": {
        "name": "NVIDIA NIM",
        "api_patterns": [r"^nvapi-"],
        "free_tier": True,
        "base_url": "https://integrate.api.nvidia.com/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "meta/llama-3.1-8b-instruct"
    },
    "together": {
        "name": "Together AI",
        "api_patterns": [r"^[a-f0-9]{40}$"],
        "free_tier": True,
        "base_url": "https://api.together.xyz/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "meta-llama/Llama-3-8b-chat-hf"
    },
    "deepseek": {
        "name": "DeepSeek",
        "api_patterns": [],
        "free_tier": False,
        "base_url": "https://api.deepseek.com/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "deepseek-chat"
    },
    "qwen": {
        "name": "Qwen",
        "api_patterns": [],
        "free_tier": False,
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "qwen-turbo"
    },
    "siliconflow": {
        "name": "SiliconFlow",
        "api_patterns": [r"^sk-tp"],
        "free_tier": True,
        "base_url": "https://api.siliconflow.cn/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "Qwen/Qwen2.5-7B-Instruct"
    },
    "cohere": {
        "name": "Cohere",
        "api_patterns": [r"^[a-zA-Z0-9]{40}$"],
        "free_tier": True,
        "base_url": "https://api.cohere.ai/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "command-r"
    },
    "mistral": {
        "name": "Mistral AI",
        "api_patterns": [],
        "free_tier": True,
        "base_url": "https://api.mistral.ai/v1",
        "models_endpoint": "/models",
        "test_endpoint": "/chat/completions",
        "test_method": "POST",
        "headers": lambda key: {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        },
        "build_payload": lambda model, key: {
            "model": model,
            "messages": [{"role": "user", "content": "Responde solo OK"}],
            "max_tokens": 2,
            "temperature": 0.0
        },
        "parse_response": lambda data: "OK" in str(data) or "ok" in str(data).lower(),
        "default_model": "mistral-small-latest"
    }
}

# ==============================================================================
# GLOBAL BUFFER
# ==============================================================================
BUFFER = {}

# ==============================================================================
# UTILIDADES
# ==============================================================================
def configure_console():
    if sys.stdout is None or sys.stderr is None:
        return False
    if sys.platform == "win32":
        try:
            os.system("chcp 65001 >nul")
        except Exception:
            pass
    return True

def detect_provider_by_key(api_key: str) -> Optional[str]:
    for provider_id, provider in PROVIDERS.items():
        for pattern in provider["api_patterns"]:
            if re.match(pattern, api_key):
                return provider_id
    return None

def list_remote_models(provider_id: str, api_key: str, timeout: int = 12) -> List[str]:
    provider = PROVIDERS[provider_id]
    if not provider["models_endpoint"]:
        return []
    
    ctx = ssl._create_unverified_context()
    url = f"{provider['base_url']}{provider['models_endpoint']}"
    
    try:
        req = urllib.request.Request(url, method="GET")
        for k, v in provider["headers"](api_key).items():
            req.add_header(k, v)
        req.add_header("Connection", "close")
        
        with urllib.request.urlopen(req, context=ctx, timeout=timeout) as res:
            data = json.loads(res.read().decode("utf-8"))
            models = []
            if isinstance(data, dict) and "data" in data:
                for m in data["data"]:
                    if isinstance(m, dict) and "id" in m:
                        models.append(m["id"])
            return models
    except Exception:
        return []

def test_single_model(provider_id: str, api_key: str, model: str, timeout: int = 12) -> Tuple[bool, float]:
    provider = PROVIDERS[provider_id]
    ctx = ssl._create_unverified_context()
    start = time.perf_counter()
    
    try:
        url = f"{provider['base_url']}{provider['test_endpoint']}"
        if "{model}" in url:
            url = url.replace("{model}", model)
        
        payload = provider["build_payload"](model, api_key)
        headers = provider["headers"](api_key)
        headers["Connection"] = "close"
        
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method=provider["test_method"]
        )
        
        with urllib.request.urlopen(req, context=ctx, timeout=timeout) as res:
            if res.status == 200:
                response_data = json.loads(res.read().decode("utf-8"))
                latency = (time.perf_counter() - start) * 1000
                is_ok = provider["parse_response"](response_data)
                return is_ok, latency
            print(f"[DEBUG] Status crudo: {res.status}")
            return False, 0
    except Exception as e:
        # SOLO PARA EL RECIBO - no es taxonomia, es el crudo
        print(f"[DEBUG] Status crudo: {getattr(e, 'code', 'sin codigo')}")
        print(f"[DEBUG] Error crudo: {e}")
        try:
            body = e.read().decode("utf-8", errors="ignore")[:500]
            print(f"[DEBUG] Respuesta cruda: {body}")
        except Exception:
            pass
        return False, 0

def parse_json_clean(file_path: str) -> Dict:
    providers = {}
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        raw_provs = data.get("settings", {}).get("providers", {})
        for p_name, p_body in raw_provs.items():
            p_clean = p_name.strip().lower()
            key = p_body.get("apiKey", "").strip()
            if not key and p_clean == "openai":
                key = p_body.get("openaiApiKey", "").strip()
            if not key:
                continue
            
            models = []
            if "models" in p_body:
                for m_obj in p_body["models"]:
                    if isinstance(m_obj, dict) and "modelId" in m_obj:
                        models.append(m_obj["modelId"])
                    elif isinstance(m_obj, str):
                        models.append(m_obj)
            
            providers[p_clean] = {"api_key": key, "models": models}
    except Exception:
        pass
    return providers

def parse_yaml_clean(file_path: str) -> Dict:
    providers = {}
    models_list = []
    current_model = {}
    in_models_block = False
    in_with_block = False
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                raw_line = line
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                
                indent = len(raw_line) - len(raw_line.lstrip())
                
                if line.startswith("models:"):
                    in_models_block = True
                    continue
                
                if in_models_block:
                    if indent == 0 and not line.startswith("-") and ":" in line:
                        if not line.startswith("models:"):
                            in_models_block = False
                            continue
                    
                    if line.startswith("-"):
                        if current_model:
                            models_list.append(current_model)
                            current_model = {}
                        in_with_block = False
                        line = line.lstrip("- ").strip()
                    
                    if ":" in line:
                        parts = line.split(":", 1)
                        k = parts[0].strip()
                        v = parts[1].strip().strip('"').strip("'")
                        
                        if k == "with":
                            in_with_block = True
                            continue
                        
                        if in_with_block:
                            if "with" not in current_model:
                                current_model["with"] = {}
                            current_model["with"][k] = v
                        else:
                            current_model[k] = v
            
            if current_model:
                models_list.append(current_model)
    except Exception:
        pass
    
    for m in models_list:
        prov = m.get("provider", "").strip().lower()
        model_name = m.get("model", "").strip()
        key = m.get("apiKey", "").strip()
        
        if not prov and "uses" in m:
            uses_part = m["uses"].split("/", 1)
            prov = uses_part[0].lower()
            model_name = m["uses"]
        
        if "with" in m and "GEMINI_API_KEY" in m["with"]:
            key = m["with"]["GEMINI_API_KEY"]
            prov = "gemini"
        
        if not prov or not key:
            continue
        
        if prov not in providers:
            providers[prov] = {"api_key": key, "models": []}
        if model_name and model_name not in providers[prov]["models"]:
            providers[prov]["models"].append(model_name)
    
    return providers

def add_to_buffer(provider_id: str, api_key: str, models: List[str]):
    global BUFFER
    
    if provider_id in BUFFER:
        if BUFFER[provider_id]["api_key"] == api_key:
            for m in models:
                if m not in BUFFER[provider_id]["models"]:
                    BUFFER[provider_id]["models"].append(m)
        else:
            new_id = f"{provider_id}_{len(BUFFER)}"
            BUFFER[new_id] = {"api_key": api_key, "models": models.copy()}
    else:
        BUFFER[provider_id] = {"api_key": api_key, "models": models.copy()}

def save_buffer_to_json():
    out_dir = os.path.join(os.getcwd(), "out")
    os.makedirs(out_dir, exist_ok=True)
    target_path = os.path.join(out_dir, "compiled_valid_keys.json")
    
    output = {"settings": {"providers": {}}}
    for prov_id, data in BUFFER.items():
        output["settings"]["providers"][prov_id] = {
            "apiKey": data["api_key"],
            "models": [{"modelId": m, "apiStyle": "openai", "nickname": m} for m in data["models"]]
        }
    
    with open(target_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)
    print(f"\n[OK] JSON guardado: {target_path}")

def save_buffer_to_yaml():
    out_dir = os.path.join(os.getcwd(), "out")
    os.makedirs(out_dir, exist_ok=True)
    target_path = os.path.join(out_dir, "compiled_valid_keys.yaml")
    
    with open(target_path, "w", encoding="utf-8") as f:
        f.write("name: Compiled Valid Keys\nversion: 1.0.0\nmodels:\n")
        for prov_id, data in BUFFER.items():
            for m in data["models"]:
                f.write(f"  - name: \"{m}\"\n")
                f.write(f"    provider: {prov_id}\n")
                f.write(f"    model: {m}\n")
                f.write(f"    apiKey: {data['api_key']}\n")
    print(f"\n[OK] YAML guardado: {target_path}")

def save_buffer_to_txt():
    out_dir = os.path.join(os.getcwd(), "out")
    os.makedirs(out_dir, exist_ok=True)
    target_path = os.path.join(out_dir, "compiled_valid_keys.txt")
    
    with open(target_path, "w", encoding="utf-8") as f:
        f.write("="*70 + "\n")
        f.write("COMPILADO DE API KEYS Y MODELOS VÁLIDOS\n")
        f.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*70 + "\n\n")
        for prov_id, data in BUFFER.items():
            provider_name = PROVIDERS.get(prov_id, {}).get("name", prov_id)
            f.write(f"Proveedor: {provider_name} (ID: {prov_id})\n")
            f.write(f"API Key: {data['api_key']}\n")
            f.write(f"Modelos válidos ({len(data['models'])}):\n")
            for m in data["models"]:
                f.write(f"  - {m}\n")
            f.write("\n" + "-"*50 + "\n\n")
    print(f"\n[OK] TXT guardado: {target_path}")

def scan_and_test(provider_id: str, api_key: str) -> Tuple[List[str], List[str]]:
    print(f"\n[>] Conectando con {PROVIDERS[provider_id]['name']}...")
    print(f"[>] Descargando catálogo remoto de modelos...")
    
    remote_models = list_remote_models(provider_id, api_key)
    if not remote_models:
        remote_models = [PROVIDERS[provider_id]['default_model']]
    
    print(f"[>] Se encontraron {len(remote_models)} modelos. Probando cada uno...\n")
    
    ok_models = []
    failed_models = []
    
    for i, model in enumerate(remote_models, 1):
        print(f"  [{i}/{len(remote_models)}] Probando: {model[:60]}... ", end="", flush=True)
        ok, latency = test_single_model(provider_id, api_key, model)
        if ok:
            print(f"[OK] ({latency:.1f} ms)")
            ok_models.append(model)
        else:
            print("[FAIL]")
            failed_models.append(model)
    
    return ok_models, failed_models

def mode_scan_file():
    files = [f for f in os.listdir('.') if f.endswith(('.json', '.yaml', '.yml')) and os.path.isfile(f)]
    
    if not files:
        print("\n[!] No se encontraron archivos JSON o YAML en el directorio actual.")
        return
    
    print("\n" + "="*70)
    print("              ARCHIVOS ENCONTRADOS")
    print("="*70)
    for i, f in enumerate(files, 1):
        print(f"  {i}. {f}")
    print(f"  {len(files)+1}. Cancelar")
    
    try:
        choice = input(f"\nSeleccione archivo [1-{len(files)+1}]: ").strip()
        idx = int(choice) - 1
        if 0 <= idx < len(files):
            target_file = files[idx]
            ext = "json" if target_file.endswith(".json") else "yaml"
            
            if ext == "json":
                extracted = parse_json_clean(target_file)
            else:
                extracted = parse_yaml_clean(target_file)
            
            if not extracted:
                print("[!] No se encontraron API keys en el archivo.")
                return
            
            print(f"\n[>] Procesando {len(extracted)} proveedor(es) desde {target_file}...")
            
            for prov_id, body in extracted.items():
                if prov_id not in PROVIDERS:
                    print(f"\n[!] Proveedor '{prov_id}' no soportado, omitiendo.")
                    continue
                
                api_key = body["api_key"]
                print(f"\n[*] Probando key para {PROVIDERS[prov_id]['name']}...")
                
                ok_models, failed_models = scan_and_test(prov_id, api_key)
                
                if ok_models:
                    add_to_buffer(prov_id, api_key, ok_models)
                    print(f"\n[OK] {len(ok_models)} modelos válidos agregados al buffer.")
                else:
                    print(f"\n[FAIL] No se encontraron modelos válidos para {PROVIDERS[prov_id]['name']}.")
        else:
            print("[!] Cancelado.")
    except ValueError:
        print("[!] Entrada inválida.")

def mode_individual_api_key():
    while True:
        print("\n" + "="*70)
        print("              MODO API KEY INDIVIDUAL")
        print("="*70)
        
        api_key = input("\nIngrese API Key (o 'v' para volver): ").strip()
        if api_key.lower() == 'v':
            return
        
        if not api_key:
            print("[!] API key no puede estar vacía.")
            continue
        
        detected = detect_provider_by_key(api_key)
        
        if detected:
            print(f"\n[DETECTADO] Proveedor: {PROVIDERS[detected]['name']}")
            print(f"[TIER] {'GRATUITO' if PROVIDERS[detected]['free_tier'] else 'PAGO'}")
            provider_id = detected
        else:
            print("\n[!] No se pudo detectar proveedor automáticamente.")
            print("\nProveedores disponibles:")
            prov_list = list(PROVIDERS.keys())
            for i, pid in enumerate(prov_list, 1):
                free_tag = " (GRATUITO)" if PROVIDERS[pid]['free_tier'] else " (PAGO)"
                print(f"  {i}. {PROVIDERS[pid]['name']}{free_tag}")
            
            try:
                choice = input(f"\nSeleccione proveedor [1-{len(prov_list)}]: ").strip()
                idx = int(choice) - 1
                if 0 <= idx < len(prov_list):
                    provider_id = prov_list[idx]
                else:
                    print("[!] Opción inválida.")
                    continue
            except ValueError:
                print("[!] Entrada inválida.")
                continue
        
        ok_models, failed_models = scan_and_test(provider_id, api_key)
        
        if ok_models:
            add_to_buffer(provider_id, api_key, ok_models)
            print(f"\n[OK] {len(ok_models)} modelos válidos agregados al buffer.")
        else:
            print(f"\n[FAIL] No se encontraron modelos válidos para {PROVIDERS[provider_id]['name']}.")
        
        input("\nPresione Enter para continuar...")
        return

def show_buffer_summary():
    if not BUFFER:
        print("\n[BUFFER] Vacío. Aún no hay keys validadas.")
        return
    
    total_models = sum(len(data["models"]) for data in BUFFER.values())
    print(f"\n[BUFFER] {len(BUFFER)} proveedor(es), {total_models} modelo(s) válido(s).")
    for prov_id, data in BUFFER.items():
        provider_name = PROVIDERS.get(prov_id, {}).get("name", prov_id)
        print(f"  - {provider_name}: {len(data['models'])} modelos")

def main():
    configure_console()
    global BUFFER
    
    print("\n" + "="*70)
    print(f"         APITESTER CENTRAL CLOUD v{__version__} - BUFFER MODE")
    print("="*70)
    print("\n[*] Modo buffer activado. Los resultados se acumulan en memoria.")
    print("[*] Al final, puedes guardar TODO en JSON, YAML o TXT.")
    
    while True:
        show_buffer_summary()
        
        print("\n" + "="*70)
        print("                     MENÚ PRINCIPAL")
        print("="*70)
        print("  1. Escanear archivo JSON/YAML")
        print("  2. Probar API key individual")
        print("  3. Guardar buffer (JSON / YAML / TXT)")
        print("  4. Limpiar buffer")
        print("  5. Salir")
        
        try:
            opc = input("\nSeleccione [1-5]: ").strip()
            
            if opc == "1":
                mode_scan_file()
            elif opc == "2":
                mode_individual_api_key()
            elif opc == "3":
                if not BUFFER:
                    print("\n[!] Buffer vacío. No hay nada que guardar.")
                    continue
                
                print("\n" + "-"*50)
                print("  Opciones de guardado:")
                print("  1. Guardar en JSON")
                print("  2. Guardar en YAML")
                print("  3. Guardar en TXT")
                print("  4. Guardar en TODOS (JSON + YAML + TXT)")
                print("  5. Volver")
                
                save_choice = input("\nSeleccione [1-5]: ").strip()
                if save_choice == "1":
                    save_buffer_to_json()
                elif save_choice == "2":
                    save_buffer_to_yaml()
                elif save_choice == "3":
                    save_buffer_to_txt()
                elif save_choice == "4":
                    save_buffer_to_json()
                    save_buffer_to_yaml()
                    save_buffer_to_txt()
                else:
                    print("[!] Cancelado.")
            elif opc == "4":
                confirm = input("\n¿Limpiar todo el buffer? (s/n): ").strip().lower()
                if confirm == 's':
                    BUFFER = {}
                    print("[OK] Buffer limpiado.")
                else:
                    print("[!] Cancelado.")
            elif opc == "5":
                if BUFFER:
                    confirm = input("\n¿Guardar antes de salir? (s/n): ").strip().lower()
                    if confirm == 's':
                        print("\n  Opciones de guardado:")
                        print("  1. JSON")
                        print("  2. YAML")
                        print("  3. TXT")
                        print("  4. TODOS")
                        final_save = input("\nSeleccione [1-4]: ").strip()
                        if final_save == "1":
                            save_buffer_to_json()
                        elif final_save == "2":
                            save_buffer_to_yaml()
                        elif final_save == "3":
                            save_buffer_to_txt()
                        elif final_save == "4":
                            save_buffer_to_json()
                            save_buffer_to_yaml()
                            save_buffer_to_txt()
                print("\n[*] Saliendo...")
                break
            else:
                print("[!] Opción inválida.")
                
        except KeyboardInterrupt:
            print("\n[!] Operación cancelada.")
            continue
        except Exception as e:
            print(f"[!] Error: {str(e)}")
            continue

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Programa interrumpido.")
    finally:
        if sys.stdout is not None:
            print("\nPresione Enter para cerrar...")
            input()
