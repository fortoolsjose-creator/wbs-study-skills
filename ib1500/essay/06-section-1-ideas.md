# IB1500 Sección 1: la idea de cada frase

Una idea por cada S. Ninguna deja un hueco para inventar. Los números se verificaron contra `Music-Dataset.xlsx` (hojas Raw Data y Clean Data) el 23 Dec 2026. Etiquetas: CO comprehension, AN analysis, CE critical evaluation, RE reflection (RE es OPTIONAL).

## 1.1 Data description (255 palabras)

### P1 (≈70 palabras, criterio principal CO)

- **1.1 P1 S1** [CO]. De dónde salen los datos: los álbumes de las listas de Rolling Stone de los 500 mejores álbumes de 2003, 2012 y 2020. La nota 1 cita el conjunto de datos.
- **1.1 P1 S2** [CO, CE]. Quién hizo el archivo: Dalla Riva y Daniels lo compilaron y el equipo del módulo lo modificó. Consecuencia para el lector: los datos son secundarios y observacionales.
- **1.1 P1 S3** [CO]. La unidad de análisis: cada fila es un álbum, y el ensayo usa cinco variables (Table 1).
- **1.1 P1 S4** [CO, AN]. Por qué sirven estas cinco: dan dos variables continuas, dos categóricas y una variable resultado (Max RS Rank), así que cada método de las Secciones 2 y 3 tiene datos con los que trabajar. Es una propiedad de las variables y se comprueba en Table 1.

### P2 (≈110 palabras, viñetas, criterios CO y CE)

- **1.1 P2 Wks bullet** [CO, CE, AN]. Wks on Billboard mide las semanas en el Billboard 200, una lista de ventas de EE. UU. Límite: depende del mercado de EE. UU. y Billboard cambió su método en diciembre de 2014 (nota 3). Se usa en 2.2 y en la Sección 3.
- **1.1 P2 Age bullet** [CO, CE]. Age mide la edad del artista cuando salió el álbum. Límite: una banda tiene un solo valor, que esconde la diferencia de edad entre sus miembros.
- **1.1 P2 Album Genre bullet** [CO, CE, AN]. Album Genre es una categoría por álbum, en cinco grupos. Límite: alguien asignó las categorías, así que las fronteras son un juicio. Se usa en 2.3.
- **1.1 P2 Artist Gender bullet** [CO, AN]. Artist Gender toma tres valores (man, woman, mixed) y describe al artista acreditado. Se usa en 2.1.
- **1.1 P2 Max RS Rank bullet** [CO, CE, RE]. Max RS Rank es el mejor puesto que alcanzó el álbum en cualquiera de las tres listas. 1 es el mejor y 500 el último, así que un número menor es un rank mejor. Límite: el álbum tiene tres oportunidades, y el mejor puesto tiende a ser un número menor que el de una sola lista. (OPTIONAL) El archivo guarda solo el mejor puesto, así que los tres puestos por lista no se pueden reconstruir.

### P3 (≈75 palabras, criterio principal CE)

- **1.1 P3 S1** [CE, CO]. A quién describen los datos: a álbumes que los críticos juzgaron entre los mejores. Consecuencia: todos son ya un éxito en algún sentido (idea de selección).
- **1.1 P3 S2** [CO, CE]. Cada lista usó votantes distintos, y la lista de 2020 se rehízo con más de 300 papeletas (nota 2). Esto marca la diferencia entre las listas de 2003 y 2020.
- **1.1 P3 S3** [AN, CE]. Consecuencia para la variable principal: Max RS Rank combina tres rankings construidos de forma distinta.
- **1.1 P3 S4** [AN, RE]. Alcance: los resultados se aplican a los álbumes de estas listas. (OPTIONAL) Cláusula en primera persona: no los extiendo a todos los álbumes.

## 1.2 Data cleaning (12 pasos)

### Parte A (pasos 1 a 5): qué se limpió

- **1.2 Paso 1 de 12 · filas antes y después** [CO, AN]. Qué decir: el archivo crudo tenía 697 observaciones, el limpio tiene 686, y se perdieron 11 (1.58%).
  Datos: 697, 686, 11 y 1.58%.
  Excel: Section 1 Data Cleaning A1:C2 (es la Table 2).
- **1.2 Paso 2 de 12 · duplicados** [CO, AN]. Qué decir: cuántos duplicados había, qué IDs tenían valores en conflicto y qué fila conservaste y por qué.
  Datos: 8 filas idénticas eliminadas. 3 IDs en conflicto: First Take, Tapestry y That's the Way of the World. En cada ID las dos filas se diferenciaban en una celda vacía, y conservaste la fila con más valores.
  Excel: Section 1 Data Cleaning D14 (11 filas en total), E14 y A22:A23. La celda vacía de cada ID se ve en Raw Data.
- **1.2 Paso 3 de 12 · otras tres acciones** [CO]. Qué decir: una frase que presenta la Table 3 y tres viñetas de una línea. Cada viñeta lleva un nombre corto, el dato y la acción.
  Datos: Rank 0, un álbum con Max RS Rank de 0 (los rankings empiezan en 1), puesto en blanco. Ortografía, Soul/Blues/Jaz en 14 filas y Mxed en 11 filas, corregidos. Outliers, 5 valores de Wks y 6 de Age sobre el percentil 99, conservados porque son valores válidos.
  Excel: Section 1 Data Cleaning D15 a D19.
- **1.2 Paso 4 de 12 · filas y outliers** [AN, CE]. Qué decir: estas tres acciones conservaron las 686 filas. Los outliers de Wks suben la media, así que la Sección 2.2 repite el test de Welch sin ellos.
  Datos: 686 filas.
  Excel: Section 2 T-test, la comprobación que quita los valores sobre el percentil 99.
- **1.2 Paso 5 de 12 · Release Year (OPTIONAL)** [CO, CE]. (OPTIONAL) Qué decir: Release Year tiene dos valores imposibles y no entra en ningún análisis.
  Datos: 1884 (Purple Rain) y 2063 (With the Beatles).
  Excel: Raw Data, columna Release Year (mínimo y máximo). Puedes borrar este paso sin que falte nada.

### Parte B (pasos 6 a 12): valores en blanco

- **1.2 Paso 6 de 12 · valores en blanco** [CO]. Qué decir: después de limpiar, cuántos valores en blanco tiene cada variable.
  Datos: Wks 114, Age 4, Album Genre 161, Artist Gender 10 y Max RS Rank 7. Antes de limpiar, Album Genre tenía 164 y Artist Gender 11.
  Excel: Section 1 Data Cleaning F15:F19 (después) y B15:B19 (antes).
- **1.2 Paso 7 de 12 · regla de los blancos** [CO, AN]. Qué decir: los valores faltantes se dejaron en blanco, así que cada análisis usa los álbumes que tienen los valores que necesita.
  Datos: ninguno nuevo.
  Excel: Section 1 Data Cleaning A26.
- **1.2 Paso 8 de 12 · casos completos** [AN]. Qué decir: la regresión necesita un valor en las cinco variables, así que conserva 426 de 686 álbumes (62%).
  Datos: 426 de 686, que es 62.1%.
  Excel: Section 3 Regression L8 (Observations).
- **1.2 Paso 9 de 12 · medias con y sin Wks** [CE]. Qué decir: el Max RS Rank medio de los álbumes sin Wks y de los álbumes con Wks, cada uno con su intervalo de confianza al 95%.
  Datos: sin Wks, media 280.0, IC95% [255.8, 304.1], n 113. Con Wks, media 237.1, IC95% [225.0, 249.2], n 566.
  Excel: Section 1 Data Cleaning A41:H45. (REQUIRED) Esta tabla no está en el archivo que subiste. Si tu versión actual no la tiene, constrúyela antes de escribir los pasos 9 a 12.
- **1.2 Paso 10 de 12 · intervalos** [AN]. Qué decir: el límite superior de un grupo (249.2) queda debajo del límite inferior del otro (255.8), así que los grupos difieren y las semanas ausentes siguen un patrón.
  Datos: 249.2 y 255.8.
  Excel: Section 1 Data Cleaning B45 (debe decir No overlap).
- **1.2 Paso 11 de 12 · explicación posible** [CE]. Qué decir: una explicación posible es que estos álbumes nunca entraron en el Billboard 200. El archivo no lo dice, así que lo marcas como conjetura.
  Datos: ninguno nuevo.
  Excel: ninguno.
- **1.2 Paso 12 de 12 · consecuencia** [CE, AN]. Qué decir: los casos completos dejan fuera álbumes peor clasificados, y la Sección 3 prueba cuánto cambia esto los resultados.
  Datos: ninguno nuevo.
  Excel: ninguno.

## 1.3.1 Continuous variables (215 palabras)

### Apertura y tres variables

- **1.3.1 frase de apertura** [CO, AN, CE]. Wks (semanas), Age (años enteros) y Max RS Rank (un puesto) son números enteros y se tratan como continuas en todas las tablas, pruebas y en la regresión. Razón: como categorías darían cientos de grupos. Coste: cada una tiene un límite (Wks empieza en 1, Max RS Rank va de 1 a 500).
- **1.3.1 Wks S1** [CO, AN]. Media 64.27 por encima de la mediana 44.5, así que la distribución tiene sesgo a la derecha (Figure 1a).
- **1.3.1 Wks S2** [CO, AN]. La mediana es el mejor valor típico: la mitad de los álbumes pasó entre 20 y 81 semanas en la lista (Q1 20.25, Q3 81).
- **1.3.1 Wks S3** [CO, CE]. La forma recuerda una distribución Poisson. La SD de 75 supera con creces las 8 semanas que daría una Poisson con media 64, así que los datos están más dispersos.
- **1.3.1 Wks S4** [AN, RE]. Pocos álbumes se quedan años (máximo 741 semanas). (OPTIONAL) Reviso esa cola antes de confiar en una media.
- **1.3.1 Age S1** [CO, AN, RE]. Media 29.66 por encima de la mediana 27, y el histograma tiene una cola larga hasta 88, así que la mediana es el valor típico (Figure 1b).
- **1.3.1 Age S2** [CO, AN, CE]. El 50% central va de 24 a 31 años, así que el artista típico tiene veintitantos al lanzar. La forma recuerda una Poisson con cola larga (SD 9.4 frente a 5.4 de una Poisson con media 29.66). Verificado: de los 8 álbumes con Age de 68 o más, 6 son Soul/Blues/Jazz o Country/Rock n' Roll y 2 no tienen género (conjetura sobre la cola). Límite: una banda tiene un solo valor de Age.
- **1.3.1 Max RS Rank S1** [CO]. El histograma es casi plano, como sería una uniforme de 1 a 500 (media esperada 250.5) (Figure 1c). Media observada 244.25.
- **1.3.1 Max RS Rank S2** [CO, AN]. Un número menor es un rank mejor, así que la media de 244 es un rank algo mejor que el centro de la escala.
- **1.3.1 Max RS Rank S3** [AN, RE]. Enlace: solo Wks tiene cola larga, así que la Sección 2 la revisa antes de confiar en una media.

## 1.3.2 Discrete variables (130 palabras)

### Género musical y género del artista

- **1.3.2 S1** [CO, AN]. Soul/Blues/Jazz es el grupo mayor (176 álbumes, 33.5%). Hip-Hop/Rap (61, 11.6%) y Other (58, 11.0%) son los menores (Table 5).
- **1.3.2 S2** [CE, AN]. Los dos grupos menores son pequeños para pruebas posteriores, y la Sección 2.3 lo revisa con la regla de conteos esperados de unos 20 o más.
- **1.3.2 S3** [CO, CE, AN]. Artist Gender: man 513 (75.9%), woman 100 (14.8%), mixed 63 (9.3%). Las mujeres son casi un álbum de cada siete. Las listas muestran quién fue grabado y canonizado (selección), y la Sección 2.1 lo usa.
- **1.3.2 mode sentence** [CO]. La moda es la categoría más común: Soul/Blues/Jazz en género musical y man en género del artista.

## 1.3.3 Relationships between variables (175 palabras)

### P1 correlaciones (≈80 palabras)

- **1.3.3 P1 correlaciones** [AN, CO]. Tres frases, una por par, cada una con fuerza, dirección y lectura sencilla. Wks y Max RS Rank: r = -0.10, más semanas con ranks algo mejores, comparten cerca de 1% de la variación (Figure 3a). Age y Max RS Rank: r = 0.06, comparten menos de 0.4% (Figure 3b). Wks y Age: r = -0.08, comparten 0.6% (Figure 3c). Verificado en tu Clean Data.
- **1.3.3 P1 reasons (conjecture labels)** [AN, CE]. Una razón por par, rotulada conjetura. Wks y rank: los álbumes que están años en la lista llegan a más críticos. Age y rank: los críticos juzgan el álbum, así que la edad del artista al lanzar no tiene una vía directa al rank. Wks y Age: los artistas mayores sacaron álbumes antes de 2014, cuando las listas contaban menos semanas (nota 3). Límite: una correlación no da causa y r se mueve con unas pocas permanencias largas.

### P2 promedios (≈95 palabras)

- **1.3.3 P2 promedios** [AN, CO]. Promedios de Max RS Rank (menor es mejor). Género musical: Hip-Hop/Rap 214.8, Country/Rock n' Roll 226.2, Soul/Blues/Jazz 233.5, New Wave/Indie Rock 270.0, Other 283.5. Género del artista: man 239.0, mixed 262.4, woman 262.9. Idea: la brecha entre géneros musicales (68.7 puestos) es mayor que la brecha entre hombres y mujeres (23.9), y eso prepara 2.1 y la Sección 3. Verificado en tu Clean Data.
- **1.3.3 P2 reason and limit** [CE, AN]. Razón (conjetura): la regla del mejor de tres listas y la reconstrucción de 2020 dieron más oportunidades a Hip-Hop/Rap (nota 2). Límite: los promedios vienen de grupos de 58 a 509 álbumes y todavía no llevan intervalos, así que una diferencia puede ser ruido. La Sección 2.1 prueba la brecha de género.
- **1.3.3 P2 closing sentence** [AN, RE]. Ningún par de variables tiene un vínculo fuerte, así que la regresión parte de señales débiles. (OPTIONAL, solo si es cierto) Cláusula en primera persona: vi la Table 7 antes de escribir las hipótesis 4 y 5.
