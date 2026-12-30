# Antonio de la Peña y Zúñiga, Bruselas, 1685: «tengo algún indicio de que se abren aquí las cartas»

[English](README.md) · **Español**

**Forma parte de la serie [Cartas en cifra](https://github.com/coforfe/cartas-cifradas).**

> **Estado:**
> - **Leídas las tres cartas**, menos dos signos. [Aquí está la lectura](lectura_pena_1685.md).
> - **La clave se ha sacado aquí**, solo con los signos de estas cartas y el castellano del *Quijote*. Antes de buscarla se apartó un pasaje; la tabla cerrada lo lee.
> - No hemos encontrado ninguna lectura anterior ([límites](#límites)).
> - Aviso en Cyphersolver: [5515](https://github.com/dbourdeau/cyphersolver/issues/5515). **Falta** la revisión de una persona experta.

**Ir a:** [Contexto y personas](#contexto-y-personas) · [Qué dice](#qué-dice-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Repetirlo](#cómo-repetirlo)

## Resumen ejecutivo

*Actualizado: 30 de diciembre de 2026.*

En el verano de 1685 **Antonio de la Peña y Zúñiga** manda noticias de Bruselas a un «Excelentísimo Señor», quizá el **duque de Béjar**. Casi todo va en claro. Pasa a la cifra cuando habla de personas:

- **El nuevo gobernador de Flandes, Agurto, quiere que su interinidad dure.** Se gana el aplauso, a algunos ministros y a los decanos de la burguesía. En Madrid confía en Manuel de Lira y en «la señora que le hizo
  maestre de campo general», cuyo marido va ganando ascendiente con el Rey.
- **La reina María Luisa escribe a Bruselas**, a una mujer llamada la Piña. Se alegra de que Agurto siga, y defiende a su nodriza, la Cantina, de cuyo castigo se queja.
- **El gobernador y la Piña:** la citó en una iglesia, iba «con afeite en la cara», y le ha puesto coche con su librea.

El 22 de agosto explica por qué cifra: «tengo algún indicio de que se abren aquí las cartas».

Es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

### Lo que sabemos

- **La tabla funciona en el pasaje apartado** (comprobado). Lee 228 letras con una nota de −2,05; la mejor de 1.000 tablas barajadas se queda en −4,22 (prueba 4).
- **Los números van en filas de cinco**: una consonante con a, e, i, o, u (comprobado). Con los números desordenados, el mismo programa da notas mucho peores (prueba 3).
- **Se leen 854 de los 856 signos con sentido**: 841 (98,2 %) tal como están escritos y 13 con una pequeña enmienda, todas [a la vista](resultados/lectura_por_signos_v1.txt).
- **Por palabras, 321 de 337 (95,3 %)** salen enteras sin tocar nada, contando los códigos de palabra ([lista](resultados/palabras_v1.tsv)). Las otras 16 llevan una enmienda, un signo sin leer o el 214, que es solo probable.
- **La historia encaja** (inferido): Agurto era el gobernador nuevo, el proceso de la Cantina acababa de ocurrir y Lira era secretario del Despacho.

### Lo que no sabemos

- **Dos signos:** la palabra 206 («las …es de los que lo solicitan ahí») y una equis tachada, que por el sentido sería «lo que».
- **Quién es la Piña**, y quiénes son De Motes y Conchillos.
- **A quién van las cartas.** Lo del duque de Béjar es una conjetura del archivo, que encaja con lo que se lee.

## Contexto y personas

**El gobierno de Flandes.** El [marqués de Grana](https://en.wikipedia.org/wiki/Ottone_Enrico_del_Caretto,_Marquis_of_Savona), gobernador de los Países Bajos españoles, murió en junio de 1685. Le sustituyó
[Francisco Antonio de Agurto](https://historia-hispanica.rah.es/biografias/1494-francisco-antonio-agurto-y-salcedo), marqués de Gastañaga. Según las cartas, en agosto y septiembre su puesto era todavía interino, y dos candidatos no lo habían aceptado.

**La Cantina.** Era Nicole Quentin, nodriza de la reina María Luisa de Orleans. En agosto de 1685 la procesaron en Madrid, le dieron tormento y la desterraron
([Echavarren](https://dialnet.unirioja.es/servlet/articulo?codigo=5582760)). La carta del 5 de septiembre cuenta cómo la defendía la Reina.

**El destinatario.** El archivo propone a Manuel Diego López de Zúñiga, [duque de Béjar](https://es.wikipedia.org/wiki/Manuel_L%C3%B3pez_de_Z%C3%BA%C3%B1iga_y_Sarmiento_de_Silva). Mandó un tercio en Flandes hasta 1684.
Eso explicaría frases como «V.E. los conoce bien» o «aunque V.E. quiere mucho a los dragones». Murió en el sitio de Buda en 1686.

**El Tur.** Era el *Tour à la mode*, el paseo donde la buena sociedad de Bruselas se dejaba ver [en carroza](https://dipot.ulb.ac.be/dspace/bitstream/2013/352868/3/STUD_014_0009.pdf).

**Quién es quién**

- *Escribe:* **Antonio de la Peña y Zúñiga**, desde Bruselas. No sabemos qué cargo tenía.
- *Nombrados en cifra:* **el señor Agurto**, el gobernador; **Lira**, [Manuel Francisco de Lira](https://dbe.rah.es/biografias/14867/manuel-francisco-de-lira-castillo), secretario del Despacho; **la Reina**, María Luisa de
  Orleans; **la Cantin**, su nodriza; **Bergeyque**, seguramente [Jan van Brouchoven, conde de Bergeyck](https://nl.wikipedia.org/wiki/Jan_van_Brouchoven), del Consejo de Finanzas (inferido); **Cristin**, quizá uno de los Christyn, juristas de Bruselas (NO VERIFICADO).
- *Sin identificar:* **la Piña**, **De Motes**, **Conchillos** y «la señora que le hizo maestre de campo general».

## Qué dice, en español y en inglés

En **negrita**, lo que está en cifra. Ortografía y puntuación modernas. Entre corchetes, lo probable. Solo se copian las frases en claro que rodean a la cifra.
Texto con la ortografía de las cartas, y notas: [español](lectura_pena_1685.md) · [inglés](lectura_pena_1685.en.md).

<!-- lectura -->
### 22 de agosto de 1685

| Español | Inglés |
|:---|:---|
| Con la noticia que ha traído este ordinario de haberse diferido la provisión de este gobierno, después de no haber tenido la aceptación de los dos propuestos, **son más vivas las esperanzas del señor Agurto de que se le continuará; y todo lo fía de la señora que le hizo maestre de campo general, con el ascendiente que va ganando su marido con el Rey.** Tales andan las cosas, que todo se puede creer. | With the news brought by this ordinary post, that the appointment to this government has been put off, the two proposed not having accepted, **Señor Agurto's hopes that he will be kept on are livelier; and he trusts wholly in the lady who had him made *maestre de campo general*, and in the ascendancy that her husband is gaining with the King.** Things are in such a state that anything can be believed. |
| **Este gobernador continúa sus máximas de ganar aplauso** por los medios que dije a V.E. en mis antecedentes. Han entrado en la confianza **el audiencier y Cristin; con esto se promete el primero afirmarse en su puesto, y que cesará la persecución que ha padecido. De Motes** se muestra con él muy diferente de lo que ha sido, pero todos desconfían unos de otros; y solo **Bergeyque** se entiende bien con **De Motes.** De este modo se hará de un mal ministro dos malos, pudiéndose haber hecho un bueno de **Bergeyq.** | **This governor goes on with his maxims for winning applause** by the means that I told Your Excellency of in my previous letters. Those who have been taken into his confidence are **the *audiencier* and Cristin; with this the former promises himself that he will be secure in his post, and that the persecution he has suffered will cease. De Motes** behaves towards him very differently from before, but they all distrust one another; and only **Bergeyque** gets on well with **De Motes.** In this way one bad minister will be turned into two bad ones, when a good one could have been made of **Bergeyq.** |
| Andenhouen queda en plena posesión de su presidencia; y siendo este el más estrecho confidente de **De Motes,** andará esto del modo que V.E. conocerá. Pero **ahí no querrán a quien sepa dar la forma que se debiera a este manejo,** porque todo lo que es quitar estas **picardías y tanto abuso** parecerá impracticable y violento. | Andenhouen remains in full possession of his presidency; and as he is the closest confidant of **De Motes,** this will go the way that Your Excellency will understand. But **over there they will not want anyone who knows how to put this management into the shape that it should have,** because anything that means doing away with these **knaveries and so much abuse** will seem impracticable and violent. |
| El príncipe de Vaudemont continúa en su indisposición, que dicen procede de melancolía; creo que durará su achaque mientras estuviere **en este gobierno el señor Agurto.** | The Prince of Vaudemont is still unwell, which they say comes from melancholy; I believe that his ailment will last for as long as **Señor Agurto is in this government.** |
| *Posdata:* Señor: esta cifra de que me ha parecido usar (porque tengo algún indicio de que se abren aquí las cartas) estará en esa secretaría, y es la que V.E. usaba con el señor don Diego. | *Postscript:* Sir: this cipher, which I have thought it best to use (because I have some indication that letters are opened here), will be in your secretariat, and is the one that Your Excellency used with Señor Don Diego. |

### 5 de septiembre de 1685

| Español | Inglés |
|:---|:---|
| **Muy estrecha es la amistad que tiene este gobernador con Lira, el cual, con las inmensas ocupaciones del Despacho, no deja de escribirle grandes volúmenes, y ahora se trabaja con mayor esfuerzo para que continúe su ínterin;** y hay quien cree que lo del duque de Villahermosa y de Balbases no ha sido más que haber querido dar algún color a este intento, porque ya se tenía entendido no aceptarían. | **Very close is the friendship that this governor has with Lira, who, for all the immense business of the *Despacho*, never fails to write him great volumes, and now they are working harder than ever for his interim term to continue;** and there are those who believe that the matter of the Duke of Villahermosa and of Balbases was no more than a wish to lend some colour to this design, because it was already understood that they would not accept. |
| **La Reina escribe con este correo a la Piña que se holgaba de que se le continuase a Agurto en este gobierno,** añadiendo estas palabras: *parce que c'est un fort honeste homme.* **Justifica la Reina a la Cantin, la llama inocente, y se queja con grande sentimiento del rigor con que la han tratado.** | **The Queen writes by this courier to La Piña that she was glad that Agurto should be kept on in this government,** adding these words: *parce que c'est un fort honeste homme* [because he is a very worthy man]. **The Queen justifies La Cantin, calls her innocent, and complains with great feeling of the harshness with which they have treated her.** |
| Acerca de este cuento tengo que decir a V.E. cosas de que se admirará V.E.; pero es menester dejarlo para cuando me vea a sus pies. Estos diantres de mujeres no saben callar nada. La Piña tiene orden de hacer la ropa blanca para Sus Majestades, **y con esto tiene pretexto de hablar muy a menudo, pública y secretamente, al señor Agurto. Un día la citó en la iglesia de las Ursulinas; estaba muy engreído y con afeite en la cara. La ha mandado dar coche, con que vemos a la señora Piña andar por estas calles y en el Tur con la librea del gobernador.** | About this tale I have things to tell Your Excellency that will astonish you; but it must be left for when I see myself at your feet. These devils of women cannot keep quiet about anything. La Piña has orders to make the linen for Their Majesties, **and with this she has a pretext to speak very often, in public and in secret, with Señor Agurto. One day he arranged to meet her in the church of the Ursulines; he was very full of himself, with make-up on his face. He has had her given a coach, and so we see Señora Piña going about these streets and in the *Tour* with the governor's livery.** |

### 19 de septiembre de 1685

| Español | Inglés |
|:---|:---|
| **Parece que este gobernador se promete un largo ínterin con las ⟨206⟩es de los que lo solicitan ahí, pues con el último correo de esa corte le han venido [respuestas] favorables, y ya se habla en que pasará a la habitación del palacio. Conoce los humores de estos pueblos, y se vale oportunamente de los medios que facilitan el buen suceso de ⟨x⟩ les ha pedido.** | **It seems that this governor promises himself a long interim with the ⟨206⟩s of those who are seeking it there, since by the last courier from that court favourable [answers] have come to him, and there is already talk of his moving into the apartments of the palace. He knows the humours of these peoples, and makes timely use of the means that ease the good outcome of ⟨x⟩ he has asked of them.** |
| Aquí han hecho ahora lo mismo [conceder el subsidio], habiendo resuelto estos comunes […] se continúe el dacio del gigote sobre la cerveza, que fue el motivo de la alteración pasada, en que hubo de perderse el marqués de Grana, y el tributo de los 7½ por ciento sobre las casas. **Ha sabido ganar a los decanos de la burguesía, y a los que eran los más opuestos;** tanto puede en esta gente la blandura y agasajos del brindis, para lo cual son buenos instrumentos Soyler y Grinberg. V.E. los conoce bien. Con que queda S.E. muy satisfecho, y aun se cree que **estas cosas contribuirán mucho a su permanencia.** | Here they have now done the same [granted the subsidy], these commons having resolved […] that the *gigote* duty on beer be continued, which was the cause of the past disturbance, in which the Marquis of Grana was nearly lost, and the tax of 7½ per cent on houses. **He has known how to win over the deans of the burghers, and those who were most opposed;** so much can gentleness and the attentions of the toast do with these people, for which Soyler and Grinberg are good instruments. Your Excellency knows them well. And so His Excellency is very satisfied, and it is even believed that **these things will contribute much to his remaining.** |
| Se han desvanecido las diligencias y nuevas proposiciones que hacían otros para entrar en este negocio con más ventajosas condiciones de las que se han asentado con Fonseca, **en que ha obrado mucho Conchillos.** Es achaque de estos hombres abrir la mano a los provechuelos. | The efforts and new proposals that others were making to enter this business, on more advantageous terms than those settled with Fonseca, have come to nothing, **in which Conchillos has had a great hand.** It is the failing of these men to open their hands to petty profits. |
<!-- /lectura -->

## La clave y el sistema de cifrado

**De quién es.** La clave se ha reconstruido aquí. La cifra era del destinatario: según la posdata del 22 de agosto, «es la que V.E. usaba con el señor don Diego», y una copia estaría en su secretaría.

![Siete signos: el 3 sin marca, ci; tachado, hi; con raya encima, pi; con punto, fi; m, s; ba, za; 215, Rey](docs/img/signos.svg)

*Dibujo propio: las formas son esquemáticas.*

En *cursiva*, los valores que no aparecen en las cartas y solo se deducen del orden.

<!-- tablas -->
**Números: sílabas en filas de cinco**

| Números | Sin marca | Tachado | Raya encima | Punto detrás |
|:---:|:---:|:---:|:---:|:---:|
| 1–6 | ca ce ci co cu que (1–6) | ha he hi ho hu (2–6) | pa pe pi po pu (2–6) | fa fe fi fo fu (1–5) |
| 10–14 | *ba* be bi *bo* bu | ya *ye* *yi* yo *yu* | va ve vi vo *vu* | da de di do *du* |
| 15, 25, 35, 45, 55 | la le li lo lu | ra re ri ro *ru* | — | — |
| 20–24 | ga ge *gi* go gu | ma me mi mo mu | sa se si so su | — |
| 30–34 | ja *je* *ji* jo ju | na ne ni no nu | ta te ti to tu | — |

**Sílabas escritas que valen otra**

| Escrito | Vale |
|:---:|:---:|
| ba be bi bo bu | za *ze* *zi* zo *zu* |
| da de di do du | *an* en in on un |
| fa fe fi fo fu | lla lle *lli* llo *llu* |

**Letras sueltas: el abecedario, dos veces**

| Vale | a | b | c | d | e | f | g | h | i | j | l | m | n | o | p | q | r | s | t | u | x | y | z |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Letra lisa | f | g | h | *i* | J | *k* | a | *b* | c | *d* | e | *s* | t | v | x | y | z | m | n | o | p | q | *r* |
| Con circunflejo | *ŝ* | t̂ | û | x̂ | ŷ | *ẑ* | m̂ | *n̂* | ô | *p̂* | q̂ | r̂ | â | b̂ | ĉ | d̂ | ê | f̂ | ĝ | ĥ | *î* | k̂ | *l̂* |

Tachadas: f̶ = a, a̶ = e, o̶ = i, e̶ = o, y̶ = s, z̶ = r, t̶ = n.
<!-- /tablas -->

**Palabras enteras:** 126 **correo**, 165 **gobernador**, 170 **gobierno**, 172 **general**, 215 **Rey**, 216 **Reina**. Probable: 214 **respuesta**. Sin leer: 206 y la x tachada. Se han sacado por el sentido, y van en orden alfabético.

**Signos sin valor:** 7, 8, 9, 300, 320, 360, 400 y los adornos grandes. Casi siempre abren o cierran un pasaje.

**Cuánta seguridad hay.** De los 883 signos, 27 no tienen valor. De los otros 856, 841 (98,2 %) se leen tal como están, 13 (1,5 %) con una enmienda y 2 no se leen. Más de la mitad de las enmiendas son una marca que falta o está mal puesta: un punto, una raya o un acento.
Están una por una en la [lectura signo a signo](resultados/lectura_por_signos_v1.txt).

## Cambios recientes y conclusiones

### Tres cartas de Bruselas, leídas sin clave previa · 30 de diciembre de 2026

- La clave ha salido de los propios signos. La idea que la abrió: los números van de cinco en cinco, una consonante con sus vocales.
- El pasaje apartado se lee con la tabla cerrada.
- Las cartas cuentan cómo un gobernador interino se busca apoyos, y lo que la reina María Luisa escribía a Bruselas.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida |
|:---:|:---|:---:|:---:|
| 1 | ¿Coinciden dos copias independientes de los signos? | Sí | 874 de 883 (99 %) |
| 2 | ¿Es una cifra de letras sueltas? | No | −2,35 por letra; el control, −1,52 (97 % de aciertos) |
| 3 | ¿Van los números en filas de cinco con a, e, i, o, u? | Sí | −3.154; con las filas barajadas, −3.546; con las vocales cambiadas, −3.419 |
| 4 | ¿Lee la tabla cerrada el pasaje apartado? (predicción sellada) | Sí | −2,05; la mejor de 1.000 barajadas, −4,22 |

En las pruebas 2 y 4 la medida es la nota media por letra en un modelo de letras del *Quijote*: cuanto más cerca de cero, más parecido al castellano. En la 3 es la nota total. Detalle y límites, en
[`informe_pena_1685.md`](informe_pena_1685.md).

## Límites

- **Puede existir un descifrado de la época, o la propia clave.** La posdata dice que la cifra estaría «en esa secretaría». En las tres cartas no hay ninguno, y las fichas de las cartas vecinas no lo nombran. NO VERIFICADO.
- **Puede haber una lectura publicada que no conozcamos.** No hemos visto la biografía del duque de Béjar de Emiliano Zarza Sánchez (2017).
- **Las palabras en código son por el sentido.** 214, «respuesta», es solo probable.
- **Quien copió los signos y buscó la clave es un modelo de Claude**, no una persona. El pasaje apartado lo copió antes de buscarla, sin intentar leerlo.
- **La prueba 4 mide si parece castellano**, no si cada palabra está bien.
- **Las fotos no están aquí.** Se miraron en el visor de PARES, sin descargarlas.

## Cómo repetirlo

Los programas solo leen la copia de estas cartas. Las pruebas 2, 3 y 4 necesitan además el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en `datos/referencia/pg2000_es_quijote.txt`). Ver [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/comparar.py .
python3 -I analisis/buscador_letras.py . control 3000000
python3 -I analisis/buscador_letras.py . carta 3000000
python3 -I analisis/buscador_filas.py . 301 8 200 orden
python3 -I analisis/prueba_apartado.py . comprobar
python3 -I analisis/edicion_1685.py .
python3 -I analisis/recuento_palabras.py .
```

## Licencia y créditos

- **Documentos e imágenes:** Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.80,D.10, D.11 y D.12, PARES ([1](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920970), [2](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920971),
  [3](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920972)). En dominio público.
- **Este trabajo:** código con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Copia y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
