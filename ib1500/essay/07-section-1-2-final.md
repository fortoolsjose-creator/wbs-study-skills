# IB1500 Sección 1.2 Data cleaning, texto completo para el ensayo

Texto en inglés listo para pegar (331 palabras, sin el título ni los pies de tabla). Cada dato sale de tu Excel. Las frases de banco van tal como están en el PDF, con el cambio mínimo para que encajen (número de tabla, "we" por "I").

## 1.2 Data cleaning

It can be seen from the data in Table 2 that the raw file has 697 observations and the cleaned file has 686, a loss of 11 (1.58%). Following this, 8 identical duplicate rows were found and removed; 3 IDs had conflicting values (First Take, Tapestry, That's the Way of the World). In each ID, the two rows differed in one blank cell. For this reason, the row with more recorded values was kept. The results obtained from the preliminary analysis of the raw data are summarised in Table 3:

- Rank 0: one impossible Max RS Rank (ranks start at 1) set to blank.
- Spelling: Soul/Blues/Jaz (14 rows) and Mxed (11 rows) corrected to Soul/Blues/Jazz and Mixed.
- Outliers: 5 Wks and 6 Age values above the 99th percentile kept as valid values.

These three actions kept all 686 rows. The Wks outliers raise the mean, so Section 2.2 repeats the Welch test without them.

It is apparent from Table 3 that, after cleaning, the file has 114 blank values in Wks, 4 in Age, 161 in Album Genre, 10 in Artist Gender and 7 in Max RS Rank. For the purpose of analysis, missing values were left blank, so each analysis uses the albums that have the values it needs. Regression analysis was used to predict the Max RS Rank. It needs a value in all five variables, so it keeps 426 of 686 albums (62%).

From this data, I can see that albums with no Wks average a Max RS Rank of 280.0 (95%CI [255.8, 304.1], n 113) and albums with Wks average 237.1 (95%CI [225.0, 249.2], n 566). The intervals do not overlap, so the two groups differ and the missing weeks follow a pattern. A possible explanation for this might be that these albums never entered the Billboard 200; the file does not say. The regression results may have been skewed by the loss of these lower-ranked albums, and Section 3 tests how far this changes the results.

TABLE 2: Sample size before and after cleaning
TABLE 3: Missing values and issues by variable

## Frases de banco usadas (9 en el texto y 1 en la frase OPTIONAL)

| Frase en el ensayo | Banco y página |
|---|---|
| It can be seen from the data in Table 2 that | Manchester p39 ("Table 1" cambia a "Table 2") |
| For this reason, | Feynman p171 ("For this reason we shall also", se usa la primera parte) |
| The results obtained from the preliminary analysis of the raw data are summarised in Table 3 | Manchester p39 (comprobada a mano en la tabla del PDF) |
| It is apparent from Table 3 that | Manchester p39 ("this table" cambia a "Table 3") |
| For the purpose of analysis, | Manchester p35 (primera cláusula) |
| Regression analysis was used to predict the | Manchester p38 |
| From this data, I can see that | Manchester p39 ("we" cambia a "I") |
| A possible explanation for this might be that | Manchester p45 y p66 |
| may have been skewed by | Manchester p66 |

La décima, "I have left out" (Feynman p158, "However, we have left out"), va en la frase OPTIONAL de abajo.

## Frase OPTIONAL (18 palabras)

Va al final del primer párrafo: I have left out Release Year, which holds two impossible values (1884 and 2063) and enters no analysis.

## Palabras

- Texto principal: 331 palabras (primer párrafo 154, segundo 177).
- Presupuesto del outline para 1.2: 185. El borrador anterior de 1.2 tenía 173 y el ensayo completo contaba 2,836 con ese borrador. Con esta versión el total sería unas 2,994, sin contar lo que añadió el outline v3 a otras secciones. Hay que recontar todo el ensayo (REQUIRED).
- Recortes en orden, con las palabras que ahorra cada uno: (a) S3 sin la frase de banco, "The regression needs a value in all five variables, so it keeps 426 of 686 albums (62%)." ahorra 9; (b) quitar "From this data, I can see that" ahorra 7; (c) quitar "These three actions kept all 686 rows." ahorra 7; (e) quitar "For the purpose of analysis," ahorra 5; (d) quitar "Following this," ahorra 2. Total 30.

## Verificación

- Cifras comprobadas contra el Excel guardado: 697 y 686 filas, pérdida 1.58%, 8 duplicados idénticos y 3 IDs en conflicto con una celda vacía de diferencia, 14 filas "Jaz" y 11 "Mxed", un rank 0, 5 valores de Wks y 6 de Age sobre el percentil 99, celdas en blanco después de limpiar (114, 4, 161, 10, 7), 426 casos completos (62.1%), y las medias de Max RS Rank con y sin Wks (280.0 con n 113 y 237.1 con n 566, con sus intervalos).
- Las 10 frases se comprobaron contra el texto de los dos PDF en la página indicada (9 por búsqueda de texto y 1 a mano).
- Sin guiones largos, sin estructuras de contraste, sin palabras de la lista 4.2.
- Sin verificar: que la Sección 2.2 de tu Excel quite justo los outliers que caen en los dos géneros que compara, y la hoja Section 1 Data Cleaning A41:H45 con la comparación de medias (tu Excel guardado no la trae).
