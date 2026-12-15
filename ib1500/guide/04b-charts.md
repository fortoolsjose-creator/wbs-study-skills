# Tramo 4B: los 10 gráficos de `Section 1 Descriptive Statistic`

Hoja de destino: `Section 1 Descriptive Statistic` (31 caracteres, Home > Format > Rename Sheet).
En Mac, si el clic derecho no responde, usa Control + clic. Si tampoco abre el panel, usa la pestaña Format > Format Pane.

## 4B-1: histogramas (barras pegadas)

Para cada uno: Name Box con los dos rangos, Insert > Column or Bar Chart > 2-D Clustered Column, título, títulos de ejes (Chart Design > Add Chart Element > Axis Titles), quitar leyenda, Format Data Series con Gap Width 0% y borde blanco.

| Figura | Name Box | Título | Eje horizontal | Eje vertical | Posición |
|---|---|---|---|---|---|
| 1a | `A49:A63,D49:D63` | Figure 1a. Histogram of Wks on Billboard | Weeks (bin) | Count | L1 |
| 1b | `A67:A81,D67:D81` | Figure 1b. Histogram of Age | Age (bin) | Count | L17 |
| 1c | `A85:A94,D85:D94` | Figure 1c. Histogram of Max RS Rank | Rank (bin) | Count | L33 |

Control: 1a empieza con 305 y 167; 1b tiene su pico de 274 en 25 a <30; 1c va entre 53 y 75.

## 4B-2: barras (Gap Width por defecto)

| Figura | Name Box | Título | Eje horizontal | Eje vertical | Posición |
|---|---|---|---|---|---|
| 2a | `A11:A15,B11:B15` | Figure 2a. Album Genre (count) | Genre | Count | V1 |
| 2b | `A20:A22,B20:B22` | Figure 2b. Artist Gender (count) | Gender | Count | V17 |
| 4a | `A35:A39,B35:B39` | Figure 4a. Average Max RS Rank by Genre | Genre | Average rank (lower = better) | V33 |
| 4b | `A42:A44,B42:B44` | Figure 4b. Average Max RS Rank by Gender | Gender | Average rank (lower = better) | V49 |

Ajustes del eje vertical en 4a y 4b: Format Axis > Number > desmarcar Linked to source y poner 0 decimales. En 4b, Bounds > Minimum = 0 (Excel lo deja en 225 y exagera la diferencia).

Control: 2a 176, 144, 86, 61, 58; 2b 513, 100, 63; 4a 233.5, 270.0, 226.2, 214.8, 283.5; 4b 239.0, 262.9, 262.4.

## 4B-3: dispersiones con línea de tendencia

Se insertan desde `Clean Data` (Name Box con dos columnas, Insert > Scatter > Scatter), se añade Chart Design > Add Chart Element > Trendline > Linear, se quita la leyenda, y se pasan a la hoja de destino con Cmd + X y Cmd + V.

| Figura | Name Box en Clean Data | Título | Eje horizontal | Eje vertical | Posición |
|---|---|---|---|---|---|
| 3a | `B2:B687,F2:F687` | Figure 3a. Max RS Rank vs Wks on Billboard (r = −0.10) | Wks on Billboard | Max RS Rank | AF1 |
| 3b | `C2:C687,F2:F687` | Figure 3b. Max RS Rank vs Age (r = 0.06) | Age | Max RS Rank | AF17 |
| 3c | `B2:B687,C2:C687` | Figure 3c. Wks on Billboard vs Age (r = −0.08) | Age | Wks on Billboard | AF33 |

Se usa el signo menos matemático (−) en los títulos para que el título no se parta en dos líneas entre el signo y el número.

Formato de los puntos (3a, 3b, 3c): Format Data Series > Fill & Line > Marker > Built-in, Size 4, Solid fill con Transparency 60%, Border sin línea. Chart más grande (unas 16 columnas por 20 filas). En 3a y 3b, eje vertical Minimum 0 y Maximum 500.

### Corrección para la 3c
Excel coloca la primera columna seleccionada (B, Wks) en el eje horizontal. La 3c necesita Age (C) en el horizontal.
Switch Row/Column falla con el aviso "The maximum number of data series per chart is 255", porque convierte cada fila en una serie.
Solución: clic en un punto de la gráfica y, en la barra de fórmulas, pegar:

```
=SERIES(,'Clean Data'!$C$2:$C$687,'Clean Data'!$B$2:$B$687,1)
```

Después, eje vertical con Minimum 0.

Control: r de las tres figuras = valores de la tabla de correlaciones (−0.1001 Rank y Wks, 0.0594 Rank y Age, −0.0782 Wks y Age). En 3c el eje horizontal va de 0 a 100 y el vertical de 0 a 800; el punto más alto (741 semanas) está a unos 29 años.

## Cierre
La hoja queda con 10 gráficos (3 histogramas, 4 barras, 3 dispersiones), cada uno con título, títulos de ejes, sin leyenda y sin tapar celdas con datos.
