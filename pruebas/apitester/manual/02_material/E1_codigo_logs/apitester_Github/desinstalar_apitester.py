#!/usr/bin/env python3
# -*- coding: utf-8 -*-
__version__ = "1.0.0"

import os
import sys
import shutil
import winreg
from pathlib import Path

TOOL_NAME = "apitester"
ORDER_NUM = "5"
PARENT_KEY = "05_APITester"

CONTEXTS = [
    r"Software\Classes\Directory\shell",
    r"Software\Classes\Directory\Background\shell",
    r"Software\Classes\*\shell",
]

USER_PROFILE = Path(os.environ["USERPROFILE"])
INSTALL_DIR = USER_PROFILE / ".apitester"

FROM_MASTER = "--from-master" in sys.argv

def log(msg):
    print(f"[DESINSTALADOR] {msg}")

def delete_registry_tree(key_handle, subkey):
    """Elimina una clave del registro y todas sus subclaves"""
    try:
        winreg.DeleteKeyEx(key_handle, subkey, winreg.KEY_WOW64_64KEY, 0)
        return True
    except WindowsError:
        try:
            parent_key = winreg.OpenKey(key_handle, subkey, 0, winreg.KEY_ALL_ACCESS)
            while True:
                try:
                    subsubkey = winreg.EnumKey(parent_key, 0)
                    delete_registry_tree(parent_key, subsubkey)
                except WindowsError:
                    break
            winreg.CloseKey(parent_key)
            winreg.DeleteKey(key_handle, subkey)
            return True
        except WindowsError:
            return False

def uninstall_context_menu():
    """Elimina la entrada de la herramienta y también la clave padre si queda vacía"""
    for context in CONTEXTS:
        parent_path = f"{context}\\{PARENT_KEY}"
        tool_path = f"{parent_path}\\shell\\{ORDER_NUM}_{TOOL_NAME}"
        
        # Eliminar la herramienta específica
        try:
            delete_registry_tree(winreg.HKEY_CURRENT_USER, tool_path)
            log(f"Registro eliminado: {tool_path}")
        except WindowsError:
            pass
        
        # Eliminar la clave padre (si está vacía)
        try:
            delete_registry_tree(winreg.HKEY_CURRENT_USER, parent_path)
            log(f"Registro padre eliminado: {parent_path}")
        except WindowsError:
            pass

def delete_install_dir():
    """Elimina toda la carpeta de instalación"""
    if INSTALL_DIR.exists():
        try:
            shutil.rmtree(INSTALL_DIR)
            log(f"Carpeta eliminada: {INSTALL_DIR}")
        except Exception as e:
            log(f"ERROR al eliminar carpeta: {e}")

def main():
    print("=" * 60)
    print(f"  DESINSTALADOR {TOOL_NAME.upper()}")
    print("=" * 60)
    
    uninstall_context_menu()
    delete_install_dir()
    
    print("\n" + "=" * 60)
    print("  DESINSTALACION COMPLETADA")
    print("=" * 60)
    print(f"  Herramienta '{TOOL_NAME}' eliminada completamente")
    print(f"  Registro y carpeta .apitester removidos")
    
    if not FROM_MASTER:
        input("\nPulse ENTER para salir...")

if __name__ == "__main__":
    main()
