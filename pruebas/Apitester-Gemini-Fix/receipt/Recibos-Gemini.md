# Recibos - Validacion Gemini

## 01_original - apitester.py (original)

Codigo sin DEBUG y sin mandar la key de Gemini.

Salida:
```
[>] Conectando con Google Gemini...
[>] Descargando catalogo remoto de modelos...
[>] Se encontraron 1 modelos. Probando cada uno...

  [1/1] Probando: gemini-2.5-flash... [FAIL]

[FAIL] No se encontraron modelos validos para Google Gemini.
```

Que muestra: solo FAIL, sin motivo. No se sabe por que fallo.

---

## 02_fix1_debug - apitester_recibo.py

Solo se agrego el DEBUG en test_single_model para imprimir el status crudo.
Todavia NO manda la key de Gemini.

Salida:
```
  [1/1] Probando: gemini-2.5-flash... [DEBUG] Status crudo: 403
[DEBUG] Error crudo: HTTP Error 403: Forbidden
[DEBUG] Respuesta cruda: {
  "error": {
    "code": 403,
    "message": "Permission denied on the service.",
    "status": "PERMISSION_DENIED"
  }
}

[FAIL]
[FAIL] No se encontraron modelos validos para Google Gemini.
```

Que muestra: la key no se mandaba, por eso daba 403 PERMISSION_DENIED.

---

## 03_fix2_gemini_manda_key - apitester_gemini_fix.py

Se mantiene el DEBUG y se repara Gemini para que mande la key con x-goog-api-key.

Salida:
```
  [1/1] Probando: gemini-2.5-flash... [DEBUG] Status crudo: 404
[DEBUG] Error crudo: HTTP Error 404: Not Found
[DEBUG] Respuesta cruda: {
  "error": {
    "code": 404,
    "message": "This model models/gemini-2.5-flash is no longer available to new users. Please update your code to use models/gemini-3.5-flash-lite for the latest features and improvements.",
    "status": "NOT_FOUND"
  }
}

[FAIL]
[FAIL] No se encontraron modelos validos para Google Gemini.
```

Que muestra: ya no es 403. La key si se manda y Google la acepta.
Ahora el problema es otro: el modelo gemini-2.5-flash ya no esta disponible para usuarios nuevos, hay que usar gemini-3.5-flash-lite.

---

## Nota de reparacion

El selector de Google tiene que hacer la comprobacion con los modelos actualizados.
Revisar todo el codigo para que todos los selectores de modelos, tanto Gemini como los demas, esten haciendo las comprobaciones de las keys con modelos disponibles para keys gratuitas.
