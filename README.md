# Antonio de la Peña y Zúñiga, Brussels, 1685: "I have some indication that letters are opened here"

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

> **Status:**
> - **The three letters are read**, except for two signs. [Here is the reading](lectura_pena_1685.en.md).
> - **The key was worked out here**, only from the signs of these letters and the Spanish of *Don Quixote*. One passage was set aside before the search; the closed table reads it.
> - We have found no earlier reading ([limits](#limits)).
> - Notice on Cyphersolver: [5515](https://github.com/dbourdeau/cyphersolver/issues/5515). Review by a human expert is **still needed**.

**Go to:** [Context and people](#context-and-people) · [What it says](#what-it-says-in-spanish-and-in-english) · [The key and the system](#the-key-and-the-cipher-system) · [Tests](#all-the-tests-in-order) · [Limits](#limits) · [Reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

In the summer of 1685 **Antonio de la Peña y Zúñiga** sends news from Brussels to a "Most Excellent Lord", perhaps the **Duke of Béjar**. Almost everything is in clear. He turns to cipher when he speaks of people:

- **The new governor of Flanders, Agurto, wants his interim term to last.** He wins applause, some of the ministers and the deans of the burghers. In Madrid he relies on Manuel de Lira and on "the lady who had him made
  *maestre de campo general*", whose husband is gaining ascendancy with the King.
- **Queen Marie Louise writes to Brussels**, to a woman called La Piña. She is glad that Agurto is staying, and defends her nurse, La Cantina, of whose punishment she complains.
- **The governor and La Piña:** he arranged to meet her in a church, he wore "make-up on his face", and he has given her a coach with his livery.

On 22 August he explains why he uses cipher: "I have some indication that letters are opened here".

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these seventeenth-century texts.

### What we know

- **The table works on the passage set aside** (checked). It reads 228 letters with a score of −2.05; the best of 1,000 shuffled tables reaches only −4.22 (test 4).
- **The numbers go in rows of five**: one consonant with a, e, i, o, u (checked). With the numbers in disorder, the same program gives much worse scores (test 3).
- **854 of the 856 signs that carry meaning are read**: 841 (98.2%) just as they are written and 13 with a small correction, all of them [in plain view](resultados/lectura_por_signos_v1.txt).
- **By words, 321 of 337 (95.3%)** come out whole with no correction, code words included ([list](resultados/palabras_v1.tsv)). The other 16 hold a correction, an unread sign or the probable 214.
- **The history fits** (inferred): Agurto was the new governor, La Cantina's trial had just taken place, and Lira was secretary of the *Despacho*.

### What we do not know

- **Two signs:** word 206 ("the …s of those who are seeking it there") and a struck-through x, which from the sense would be "what".
- **Who La Piña is**, and who De Motes and Conchillos are.
- **Who the letters are for.** The Duke of Béjar is a guess by the archive, which fits what is read.

## Context and people

**The government of Flanders.** The [Marquis of Grana](https://en.wikipedia.org/wiki/Ottone_Enrico_del_Caretto,_Marquis_of_Savona), governor of the Spanish Netherlands, died in June 1685. He was succeeded by
[Francisco Antonio de Agurto](https://historia-hispanica.rah.es/biografias/1494-francisco-antonio-agurto-y-salcedo), Marquis of Gastañaga. According to the letters, in August and September his post was still an interim one, and two candidates had not accepted it.

**La Cantina.** She was Nicole Quentin, the nurse of Queen Marie Louise of Orléans. In August 1685 she was tried in Madrid, tortured and banished
([Echavarren](https://dialnet.unirioja.es/servlet/articulo?codigo=5582760)). The letter of 5 September tells how the Queen defended her.

**The addressee.** The archive proposes Manuel Diego López de Zúñiga, [Duke of Béjar](https://es.wikipedia.org/wiki/Manuel_L%C3%B3pez_de_Z%C3%BA%C3%B1iga_y_Sarmiento_de_Silva). He commanded a *tercio* in Flanders until 1684.
That would explain phrases such as "Your Excellency knows them well" or "although Your Excellency is very fond of the dragoons". He died at the siege of Buda in 1686.

**The Tur.** This was the *Tour à la mode*, the promenade where Brussels society went to be seen [in its carriages](https://dipot.ulb.ac.be/dspace/bitstream/2013/352868/3/STUD_014_0009.pdf).

**Who is who**

- *Writes:* **Antonio de la Peña y Zúñiga**, from Brussels. We do not know what post he held.
- *Named in cipher:* **Señor Agurto**, the governor; **Lira**, [Manuel Francisco de Lira](https://dbe.rah.es/biografias/14867/manuel-francisco-de-lira-castillo), secretary of the *Despacho*; **the Queen**, Marie Louise of
  Orléans; **La Cantin**, her nurse; **Bergeyque**, surely [Jan van Brouchoven, Count of Bergeyck](https://nl.wikipedia.org/wiki/Jan_van_Brouchoven), of the Council of Finance (inferred); **Cristin**, perhaps one of the Christyns, jurists of Brussels (NOT VERIFIED).
- *Not identified:* **La Piña**, **De Motes**, **Conchillos** and "the lady who had him made *maestre de campo general*".

## What it says, in Spanish and in English

In **bold**, what is in cipher. Modern spelling and punctuation. In square brackets, what is probable. Only the sentences in clear around the cipher are given.
Text with the spelling of the letters, and notes: [Spanish](lectura_pena_1685.md) · [English](lectura_pena_1685.en.md).

<!-- lectura -->
### 22 August 1685

| Spanish | English |
|:---|:---|
| Con la noticia que ha traído este ordinario de haberse diferido la provisión de este gobierno, después de no haber tenido la aceptación de los dos propuestos, **son más vivas las esperanzas del señor Agurto de que se le continuará; y todo lo fía de la señora que le hizo maestre de campo general, con el ascendiente que va ganando su marido con el Rey.** Tales andan las cosas, que todo se puede creer. | With the news brought by this ordinary post, that the appointment to this government has been put off, the two proposed not having accepted, **Señor Agurto's hopes that he will be kept on are livelier; and he trusts wholly in the lady who had him made *maestre de campo general*, and in the ascendancy that her husband is gaining with the King.** Things are in such a state that anything can be believed. |
| **Este gobernador continúa sus máximas de ganar aplauso** por los medios que dije a V.E. en mis antecedentes. Han entrado en la confianza **el audiencier y Cristin; con esto se promete el primero afirmarse en su puesto, y que cesará la persecución que ha padecido. De Motes** se muestra con él muy diferente de lo que ha sido, pero todos desconfían unos de otros; y solo **Bergeyque** se entiende bien con **De Motes.** De este modo se hará de un mal ministro dos malos, pudiéndose haber hecho un bueno de **Bergeyq.** | **This governor goes on with his maxims for winning applause** by the means that I told Your Excellency of in my previous letters. Those who have been taken into his confidence are **the *audiencier* and Cristin; with this the former promises himself that he will be secure in his post, and that the persecution he has suffered will cease. De Motes** behaves towards him very differently from before, but they all distrust one another; and only **Bergeyque** gets on well with **De Motes.** In this way one bad minister will be turned into two bad ones, when a good one could have been made of **Bergeyq.** |
| Andenhouen queda en plena posesión de su presidencia; y siendo este el más estrecho confidente de **De Motes,** andará esto del modo que V.E. conocerá. Pero **ahí no querrán a quien sepa dar la forma que se debiera a este manejo,** porque todo lo que es quitar estas **picardías y tanto abuso** parecerá impracticable y violento. | Andenhouen remains in full possession of his presidency; and as he is the closest confidant of **De Motes,** this will go the way that Your Excellency will understand. But **over there they will not want anyone who knows how to put this management into the shape that it should have,** because anything that means doing away with these **knaveries and so much abuse** will seem impracticable and violent. |
| El príncipe de Vaudemont continúa en su indisposición, que dicen procede de melancolía; creo que durará su achaque mientras estuviere **en este gobierno el señor Agurto.** | The Prince of Vaudemont is still unwell, which they say comes from melancholy; I believe that his ailment will last for as long as **Señor Agurto is in this government.** |
| *Posdata:* Señor: esta cifra de que me ha parecido usar (porque tengo algún indicio de que se abren aquí las cartas) estará en esa secretaría, y es la que V.E. usaba con el señor don Diego. | *Postscript:* Sir: this cipher, which I have thought it best to use (because I have some indication that letters are opened here), will be in your secretariat, and is the one that Your Excellency used with Señor Don Diego. |

### 5 September 1685

| Spanish | English |
|:---|:---|
| **Muy estrecha es la amistad que tiene este gobernador con Lira, el cual, con las inmensas ocupaciones del Despacho, no deja de escribirle grandes volúmenes, y ahora se trabaja con mayor esfuerzo para que continúe su ínterin;** y hay quien cree que lo del duque de Villahermosa y de Balbases no ha sido más que haber querido dar algún color a este intento, porque ya se tenía entendido no aceptarían. | **Very close is the friendship that this governor has with Lira, who, for all the immense business of the *Despacho*, never fails to write him great volumes, and now they are working harder than ever for his interim term to continue;** and there are those who believe that the matter of the Duke of Villahermosa and of Balbases was no more than a wish to lend some colour to this design, because it was already understood that they would not accept. |
| **La Reina escribe con este correo a la Piña que se holgaba de que se le continuase a Agurto en este gobierno,** añadiendo estas palabras: *parce que c'est un fort honeste homme.* **Justifica la Reina a la Cantin, la llama inocente, y se queja con grande sentimiento del rigor con que la han tratado.** | **The Queen writes by this courier to La Piña that she was glad that Agurto should be kept on in this government,** adding these words: *parce que c'est un fort honeste homme* [because he is a very worthy man]. **The Queen justifies La Cantin, calls her innocent, and complains with great feeling of the harshness with which they have treated her.** |
| Acerca de este cuento tengo que decir a V.E. cosas de que se admirará V.E.; pero es menester dejarlo para cuando me vea a sus pies. Estos diantres de mujeres no saben callar nada. La Piña tiene orden de hacer la ropa blanca para Sus Majestades, **y con esto tiene pretexto de hablar muy a menudo, pública y secretamente, al señor Agurto. Un día la citó en la iglesia de las Ursulinas; estaba muy engreído y con afeite en la cara. La ha mandado dar coche, con que vemos a la señora Piña andar por estas calles y en el Tur con la librea del gobernador.** | About this tale I have things to tell Your Excellency that will astonish you; but it must be left for when I see myself at your feet. These devils of women cannot keep quiet about anything. La Piña has orders to make the linen for Their Majesties, **and with this she has a pretext to speak very often, in public and in secret, with Señor Agurto. One day he arranged to meet her in the church of the Ursulines; he was very full of himself, with make-up on his face. He has had her given a coach, and so we see Señora Piña going about these streets and in the *Tour* with the governor's livery.** |

### 19 September 1685

| Spanish | English |
|:---|:---|
| **Parece que este gobernador se promete un largo ínterin con las ⟨206⟩es de los que lo solicitan ahí, pues con el último correo de esa corte le han venido [respuestas] favorables, y ya se habla en que pasará a la habitación del palacio. Conoce los humores de estos pueblos, y se vale oportunamente de los medios que facilitan el buen suceso de ⟨x⟩ les ha pedido.** | **It seems that this governor promises himself a long interim with the ⟨206⟩s of those who are seeking it there, since by the last courier from that court favourable [answers] have come to him, and there is already talk of his moving into the apartments of the palace. He knows the humours of these peoples, and makes timely use of the means that ease the good outcome of ⟨x⟩ he has asked of them.** |
| Aquí han hecho ahora lo mismo [conceder el subsidio], habiendo resuelto estos comunes […] se continúe el dacio del gigote sobre la cerveza, que fue el motivo de la alteración pasada, en que hubo de perderse el marqués de Grana, y el tributo de los 7½ por ciento sobre las casas. **Ha sabido ganar a los decanos de la burguesía, y a los que eran los más opuestos;** tanto puede en esta gente la blandura y agasajos del brindis, para lo cual son buenos instrumentos Soyler y Grinberg. V.E. los conoce bien. Con que queda S.E. muy satisfecho, y aun se cree que **estas cosas contribuirán mucho a su permanencia.** | Here they have now done the same [granted the subsidy], these commons having resolved […] that the *gigote* duty on beer be continued, which was the cause of the past disturbance, in which the Marquis of Grana was nearly lost, and the tax of 7½ per cent on houses. **He has known how to win over the deans of the burghers, and those who were most opposed;** so much can gentleness and the attentions of the toast do with these people, for which Soyler and Grinberg are good instruments. Your Excellency knows them well. And so His Excellency is very satisfied, and it is even believed that **these things will contribute much to his remaining.** |
| Se han desvanecido las diligencias y nuevas proposiciones que hacían otros para entrar en este negocio con más ventajosas condiciones de las que se han asentado con Fonseca, **en que ha obrado mucho Conchillos.** Es achaque de estos hombres abrir la mano a los provechuelos. | The efforts and new proposals that others were making to enter this business, on more advantageous terms than those settled with Fonseca, have come to nothing, **in which Conchillos has had a great hand.** It is the failing of these men to open their hands to petty profits. |
<!-- /lectura -->

## The key and the cipher system

**Whose it is.** The key was reconstructed here. The cipher belonged to the addressee: according to the postscript of 22 August, it "is the one that Your Excellency used with Señor Don Diego", and a copy would be in his secretariat.

![Seven signs: 3 with no mark, ci; struck through, hi; with a stroke above, pi; with a dot, fi; m, s; ba, za; 215, Rey, the King](docs/img/signs.svg)

*Our own drawing: the shapes are schematic.*

In *italics*, values that do not appear in the letters and are deduced only from the order.

<!-- tablas -->
**Numbers: syllables in rows of five**

| Numbers | No mark | Struck through | Stroke above | Dot after |
|:---:|:---:|:---:|:---:|:---:|
| 1–6 | ca ce ci co cu que (1–6) | ha he hi ho hu (2–6) | pa pe pi po pu (2–6) | fa fe fi fo fu (1–5) |
| 10–14 | *ba* be bi *bo* bu | ya *ye* *yi* yo *yu* | va ve vi vo *vu* | da de di do *du* |
| 15, 25, 35, 45, 55 | la le li lo lu | ra re ri ro *ru* | — | — |
| 20–24 | ga ge *gi* go gu | ma me mi mo mu | sa se si so su | — |
| 30–34 | ja *je* *ji* jo ju | na ne ni no nu | ta te ti to tu | — |

**Written syllables that stand for another**

| Written | Stands for |
|:---:|:---:|
| ba be bi bo bu | za *ze* *zi* zo *zu* |
| da de di do du | *an* en in on un |
| fa fe fi fo fu | lla lle *lli* llo *llu* |

**Single letters: the alphabet, twice**

| Stands for | a | b | c | d | e | f | g | h | i | j | l | m | n | o | p | q | r | s | t | u | x | y | z |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Plain letter | f | g | h | *i* | J | *k* | a | *b* | c | *d* | e | *s* | t | v | x | y | z | m | n | o | p | q | *r* |
| With circumflex | *ŝ* | t̂ | û | x̂ | ŷ | *ẑ* | m̂ | *n̂* | ô | *p̂* | q̂ | r̂ | â | b̂ | ĉ | d̂ | ê | f̂ | ĝ | ĥ | *î* | k̂ | *l̂* |

Struck through: f̶ = a, a̶ = e, o̶ = i, e̶ = o, y̶ = s, z̶ = r, t̶ = n.
<!-- /tablas -->

**Whole words:** 126 **correo** (courier), 165 **gobernador** (governor), 170 **gobierno** (government), 172 **general**, 215 **Rey** (King), 216 **Reina** (Queen). Probable: 214 **respuesta** (answer). Not read: 206 and the struck-through x.
They were found from the sense, and they are in alphabetical order.

**Signs with no value:** 7, 8, 9, 300, 320, 360, 400 and the large flourishes. They almost always open or close a passage.

**How certain it is.** Of the 883 signs, 27 have no value. Of the other 856, 841 (98.2%) are read just as they stand, 13 (1.5%) with a correction, and 2 are not read. More than half of the corrections are a mark that is missing or misplaced: a dot, a stroke or an accent.
They are listed one by one in the [sign-by-sign reading](resultados/lectura_por_signos_v1.txt).

## Recent changes and conclusions

### Three letters from Brussels, read with no earlier key · 30 December 2026

- The key came from the signs themselves. The idea that opened it: the numbers go in fives, one consonant with its vowels.
- The passage set aside is read with the closed table.
- The letters tell how an interim governor looks for support, and what Queen Marie Louise was writing to Brussels.

## All the tests, in order

| Test | Question | Result | Measure |
|:---:|:---|:---:|:---:|
| 1 | Do two independent copies of the signs agree? | Yes | 874 of 883 (99%) |
| 2 | Is it a cipher of single letters? | No | −2.35 per letter; the control, −1.52 (97% right) |
| 3 | Do the numbers go in rows of five with a, e, i, o, u? | Yes | −3,154; with the rows shuffled, −3,546; with the vowels changed, −3,419 |
| 4 | Does the closed table read the passage set aside? (sealed prediction) | Yes | −2.05; the best of 1,000 shuffled tables, −4.22 |

In tests 2 and 4 the measure is the mean score per letter in a letter model of *Don Quixote*: the closer to zero, the more like Spanish. In test 3 it is the total score. Detail and limits in
[`informe_pena_1685.md`](informe_pena_1685.md) (in Spanish).

## Limits

- **A decipherment of the time may exist, or the key itself.** The postscript says that the cipher would be "in your secretariat". There is none in the three letters, and the records of the neighbouring letters do not mention one. NOT VERIFIED.
- **There may be a published reading that we do not know of.** We have not seen Emiliano Zarza Sánchez's biography of the Duke of Béjar (2017).
- **The code words come from the sense.** 214, "answer", is only probable.
- **Whoever copied the signs and searched for the key is a Claude model**, not a person. It copied the passage set aside before searching, without trying to read it.
- **Test 4 measures whether it looks like Spanish**, not whether each word is right.
- **The photographs are not here.** They were viewed in the PARES viewer and not downloaded.

## How to reproduce it

The programs only read the copy of these letters. Tests 2, 3 and 4 also need the text of *Don Quixote* (Project Gutenberg, book 2000, at `datos/referencia/pg2000_es_quijote.txt`). See [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/comparar.py .
python3 -I analisis/buscador_letras.py . control 3000000
python3 -I analisis/buscador_letras.py . carta 3000000
python3 -I analisis/buscador_filas.py . 301 8 200 orden
python3 -I analisis/prueba_apartado.py . comprobar
python3 -I analisis/edicion_1685.py .
python3 -I analisis/recuento_palabras.py .
```

## Licence and credits

- **Documents and images:** Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.80,D.10, D.11 and D.12, PARES ([1](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920970), [2](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920971),
  [3](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3920972)). In the public domain.
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription and reading made with Claude Code (Claude, by Anthropic), directed by the author.
