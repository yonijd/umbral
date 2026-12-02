#!/usr/bin/env python3
# -*- coding: utf-8 -*-
__version__ = "1.0.0"

import os
import sys
import shutil
import winreg
from pathlib import Path

TOOL_NAME = "apitester"
TOOL_LABEL = "5 Test API Keys"
PARENT_KEY = "05_APITester"
PARENT_LABEL = "API Tester"
ORDER_NUM = "5"

SCRIPT_DIR = Path(__file__).parent.absolute()
SOURCE_SCRIPT = SCRIPT_DIR / f"{TOOL_NAME}.py"
SOURCE_UNINSTALL_PY = SCRIPT_DIR / f"desinstalar_{TOOL_NAME}.py"
SOURCE_UNINSTALL_BAT = SCRIPT_DIR / f"desinstalar_{TOOL_NAME}.bat"

USER_PROFILE = Path(os.environ["USERPROFILE"])
INSTALL_DIR = USER_PROFILE / ".apitester"
DEST_SCRIPT = INSTALL_DIR / f"{TOOL_NAME}.py"
DEST_UNINSTALL_PY = INSTALL_DIR / f"desinstalar_{TOOL_NAME}.py"
DEST_UNINSTALL_BAT = INSTALL_DIR / f"desinstalar_{TOOL_NAME}.bat"

FROM_MASTER = "--from-master" in sys.argv

def log(msg):
    print(f"[INSTALADOR] {msg}")

def ensure_install_dir():
    INSTALL_DIR.mkdir(parents=True, exist_ok=True)
    log(f"Directorio creado: {INSTALL_DIR}")

def copy_file(src, dst, name):
    if not src.exists():
        log(f"ERROR: No se encuentra {src}")
        return False
    shutil.copy2(src, dst)
    log(f"Copiado: {name}")
    return True

def create_registry_key(path, name, value):
    try:
        key = winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, path, 0, winreg.KEY_WRITE)
        winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)
        winreg.CloseKey(key)
        log(f"Registro: {path}")
        return True
    except Exception as e:
        log(f"ERROR: {e}")
        return False

def install_context_menu():
    python_exe = sys.executable
    script_path = DEST_SCRIPT
    base_cmd = f'"{python_exe}" "{script_path}"'
    
    contexts = [
        (r"Software\Classes\Directory\shell", "%1"),
        (r"Software\Classes\Directory\Background\shell", "%V"),
        (r"Software\Classes\*\shell", "%1"),
    ]
    
    for base_reg, arg in contexts:
        parent_path = f"{base_reg}\\{PARENT_KEY}"
        
        create_registry_key(parent_path, "MUIVerb", PARENT_LABEL)
        create_registry_key(parent_path, "SubCommands", "")
        create_registry_key(parent_path, "Icon", "imageres.dll,113")
        
        shell_path = f"{parent_path}\\shell"
        create_registry_key(shell_path, "", "")
        
        tool_path = f"{shell_path}\\{ORDER_NUM}_{TOOL_NAME}"
        create_registry_key(tool_path, "", TOOL_LABEL)
        create_registry_key(tool_path, "Icon", "imageres.dll,113")
        
        cmd_path = f"{tool_path}\\command"
        cmd_value = f'{base_cmd} "{arg}"'
        create_registry_key(cmd_path, "", cmd_value)

def main():
    print("=" * 60)
    print(f"  INSTALADOR {TOOL_NAME.upper()}")
    print("=" * 60)
    
    ensure_install_dir()
    copy_file(SOURCE_SCRIPT, DEST_SCRIPT, f"{TOOL_NAME}.py")
    copy_file(SOURCE_UNINSTALL_PY, DEST_UNINSTALL_PY, f"desinstalar_{TOOL_NAME}.py")
    copy_file(SOURCE_UNINSTALL_BAT, DEST_UNINSTALL_BAT, f"desinstalar_{TOOL_NAME}.bat")
    install_context_menu()
    
    print("\n" + "=" * 60)
    print("  INSTALACION COMPLETADA")
    print("=" * 60)
    print(f"  Archivos copiados a: {INSTALL_DIR}")
    print(f"  Entrada en menu: {TOOL_LABEL}")
    
    if not FROM_MASTER:
        input("\nPulse ENTER para salir...")

if __name__ == "__main__":
    main()
