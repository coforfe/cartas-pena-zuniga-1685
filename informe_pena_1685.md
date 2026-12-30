# Informe: tres cartas en cifra de Antonio de la Peña y Zúñiga (Bruselas, agosto y septiembre de 1685)

Archivo Histórico de la Nobleza, OSUNA,CT.80,D.10 (22-8-1685), D.11 (5-9-1685) y D.12 (19-9-1685); PARES [3920970](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920970),
[3920971](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920971) y [3920972](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920972).
Estudio histórico, lingüístico y paleográfico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos. Escrito el 2026-12-30.

## La idea general

Las cartas están casi todas en claro, con dieciocho trozos en cifra. No se conocía la clave. Se copiaron los signos, se apartó un pasaje y se buscó una tabla con los demás. La clave salió al suponer que los números van
en filas de cinco: una consonante con a, e, i, o, u. Con la tabla cerrada se abrió el pasaje apartado, y se lee.

## Qué hay en las cartas

- 22 imágenes vistas en PARES. Hay cifra en nueve: D.10, imágenes 1, 2, 4 y 5; D.11, 4 y 5; D.12, 1, 2 y 3. No hay ningún descifrado.
- **La posdata del 22 de agosto habla de la cifra** (comprobado): «Esta cifra de que me ha parecido vsar (porque tengo algún indicio de que se abren aquí las cartas) estará en essa Secretaría, y es la que V.E. vsaua con el S.r D.n Diego».
- El destinatario no se nombra en la cifra. La ficha dice «posiblemente» el duque de Béjar. Encaja (inferido): mandó un tercio en Flandes hasta 1684, y las cartas le hablan como a quien conoce a la gente de Bruselas.

## La copia de los signos

- A ojo, desde el visor, ampliando entre 1,5 y 3 veces. Reglas: [`protocolo_transcripcion_v1.md`](analisis/protocolo_transcripcion_v1.md).
- **Copia A:** la hizo el mismo modelo de Claude que luego buscó la clave, antes de buscarla. **Copia B:** otro modelo de Claude, que no vio la copia A ni la clave. Ninguna se ha corregido.
- **Consenso:** [`consenso_v1.txt`](transcripcion/consenso_v1.txt). Es la copia A con cuatro signos cambiados y una duda resuelta, tras mirar de nuevo los sitios en que difieren.
- Son 883 signos, 143 distintos, y 36 adornos o pasos a texto en claro.

## Cómo se encontró la clave

1. **Una letra por signo.** Descartado (prueba 2).
2. **Letras y sílabas sin orden ninguno.** El buscador fallaba también en los controles: acertaba entre el 3 % y el 33 % de los signos. Con unos 720 signos no basta. No se usó.
3. **Filas de cinco.** Los números sin marca terminan en 0-4 o van de 1 a 5, y lo mismo los que llevan raya, tachado o punto. Se probó que cada fila fuese una consonante con sus cinco vocales (prueba 3). Aparecieron palabras castellanas largas.
4. **El resto, a mano.** Con las filas puestas se leyeron las frases y se vio que las letras sueltas siguen el abecedario dos veces, y que 15, 25, 35, 45, 55 son la le li lo lu (tachados, ra re ri ro ru). La tabla se cerró en
   [`tabla_1685.py`](analisis/tabla_1685.py) y no se ha cambiado.

## Pruebas

### Prueba 1 · ¿Coinciden las dos copias?

- **Script:** `analisis/comparar.py`.
- **Resultado:** 874 signos iguales de 883 (99 %).
- **Límite:** las dos copias son de modelos de Claude; pueden compartir un error.

### Prueba 2 · ¿Vale cada signo una letra?

- **Script:** `analisis/buscador_letras.py`. **Resultados:** `resultados/letras_control.txt` y `letras_carta.txt`.
- **Control:** un trozo del *Quijote* del mismo tamaño, escrito con una tabla inventada. Se resuelve: 97 % de aciertos, −1,52 por letra.
- **Resultado:** en la carta, la mejor tabla da −2,35 por letra y no se lee. No es una cifra de letras sueltas.

### Prueba 3 · ¿Van los números en filas de cinco?

- **Script:** `analisis/buscador_filas.py`. **Semilla:** 301; ocho arranques por caso. **Resultados:** `resultados/filas_*.txt`. No se hizo predicción sellada. El pasaje apartado no entra.

| Reparto de los números | Mejor nota | Peor nota |
|:---:|:---:|:---:|
| En su orden | −3.153,6 | −3.436,4 |
| Barajados entre las filas | −3.545,5 | −3.675,5 |
| Con las vocales en otro orden | −3.419,2 | −3.717,0 |

- **Resultado:** el orden natural gana con claridad. La distancia a los barajados es de casi 400 puntos.
- **Límite:** es una comparación entre pocos arranques, no una probabilidad. El programa acierta casi todas las filas, no todas; la tabla final se terminó leyendo.

### Prueba 4 · ¿Lee la tabla cerrada el pasaje apartado?

- **Script:** `analisis/prueba_apartado.py`. **Semilla:** 20285101. **Predicción sellada:** sí, en el commit `47364f2`, antes de abrir el pasaje ([`prediccion_apartado.md`](resultados/prediccion_apartado.md)).
- **Pasaje:** los once renglones de cifra de la primera página de D.12, apartados antes de contar o buscar nada.
- **Antes de mirar.** Se predijo una nota mejor que −2,2 y que la de 1.000 tablas barajadas; al menos el 85 % de los signos dentro de palabras con sentido; y que encajasen dos de cada tres signos que no salían en el resto y cuyo valor venía solo del orden.
- **Resultado.** Se cumple.

| Texto | Letras | Tabla | Media de las barajadas | Mejor de las barajadas |
|:---:|:---:|:---:|:---:|:---:|
| Fuera del apartado | 991 | −2,191 | −5,674 | −4,612 |
| Apartado | 228 | −2,052 | −5,346 | −4,220 |

  De los nueve signos predichos solo por el orden, siete dan el valor previsto (b̂, ĥ, 1., 10 y 32 tachados, 6 tachado y «du»). El octavo estaba mal copiado: era 14 y no 14 tachado. El noveno, 32, está por 32 con raya: falta la marca.
- **Límite.** El pasaje lo copió quien buscaba la clave, sin intentar leerlo. La nota mide si parece castellano, no si cada palabra está bien.

## Cuánto se lee

De [`recuento_v1.json`](resultados/recuento_v1.json), que escribe `analisis/edicion_1685.py`:

| Signos | Número | Parte |
|:---|:---:|:---:|
| Con sentido | 856 | 100 % |
| Leídos tal como están | 841 | 98,2 % |
| Leídos con una enmienda | 13 | 1,5 % |
| Sin leer | 2 | 0,2 % |
| Sin valor (7, 8, 9, 300, 320, 360, 400 y un garabato) | 27 | aparte |

- Entre los 841 está el 214, «respuesta», que es solo probable.
- **Por palabras** (`analisis/recuento_palabras.py`, `resultados/palabras_v1.tsv`): de 337, 309 salen enteras de la tabla de letras y sílabas (91,7 %) y 12 son códigos de palabra seguros por el sentido: 321 (95,3 %). Quedan fuera 13 con enmienda, 2 con un signo sin leer y la del 214.
- **Las 13 enmiendas** están en [`edicion_1685_datos.py`](analisis/edicion_1685_datos.py): en siete falta una marca o la raya está mal puesta; en cuatro hay un signo equivocado; uno está tapado por un borrón y otro sobra.
- La lectura en palabras se compara, letra a letra, con lo que dan los signos: coinciden los quince apartados en que está dividida.

## Qué es comprobado, qué inferido y qué no

- **Comprobado:** el sistema de filas, los valores de las sílabas y de las letras que salen en las cartas, la posdata, las fechas y la firma.
- **Inferido:** las palabras en código, por el sentido y por ir en orden alfabético; que Bergeyque es el conde de Bergeyck; que el destinatario es el duque de Béjar; los valores en cursiva de la tabla, que no salen en las cartas.
- **NO VERIFICADO:** quiénes son la Piña, De Motes, Cristin, Conchillos, la señora que protege a Agurto y don Diego; si existe la clave original o un descifrado de la época.

## Si alguien las había leído antes

No hemos encontrado ninguna lectura anterior (2026-12-30). En el catálogo de [Cyphersolver](https://github.com/dbourdeau/cyphersolver) están como abiertas, número 2705, sin que nadie hubiera visto la cifra. Las fichas de PARES resumen
solo la parte en claro. No hemos visto la biografía del duque de Béjar de Emiliano Zarza Sánchez (2017), que podría citarlas.
