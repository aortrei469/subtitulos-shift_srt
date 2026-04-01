# shift_srt.py

Script en Python para deslocar los tiempos de subtítulos en archivos SRT.

## Uso

```bash
python3 shift_srt.py <entrada.srt> <salida.srt> <segundos>
```

- **segundos positivos** (ej. `5`): adelanta los subtítulos
- **segundos negativos** (ej. `-5`): retrasa los subtítulos

## Ejemplos

Adelantar 5 segundos:
```bash
python3 shift_srt.py ejemplo.srt ejemplo_adelantado.srt 5
```

Retrasar 3 segundos:
```bash
python3 shift_srt.py ejemplo.srt ejemplo_retrasado.srt -3
```

## Formato de tiempo

El script acepta timestamps en formato SRT estándar:
```
00:00:39,856 --> 00:00:44,319
```

Y maneja correctamente timestamps con coma o punto decimal.

## Notas

- Los tiempos no pueden ser negativos (se convierten a 0)
- El archivo de salida se guarda en UTF-8
