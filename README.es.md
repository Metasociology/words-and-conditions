# Words & Conditions

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## ¿Qué dicen los seres humanos y en qué condiciones?

**Según lo que digamos y ante quién lo digamos, ¿qué queda registrado y qué queda fuera?**

Empezamos por averiguar quién dijo qué, a quién, en qué circunstancias y cómo quedaron registradas esas palabras. Partimos de la hipótesis de que tanto la psicología de cada persona como su entorno social influyen en lo que dice y escribe.

Estudiamos lo que la humanidad ha dejado registrado a lo largo de su historia en relatos orales y testimonios, leyes y documentos institucionales, obras literarias, textos religiosos, obras históricas, textos periodísticos y conversaciones en línea. ¿Hasta qué punto permiten estos registros explicar el comportamiento humano y el cambio social?

[Preguntas de investigación](INDEX.es.md) · [Registro de investigación](RESEARCH.md#es) · [Cómo contribuir](CONTRIBUTING.md#es) · [Cómo citar](CITATION.cff) · [Licencias](LICENSING.md#es)

<a id="programa-de-investigación-metasociology--44"></a>

## Cuarta línea de investigación de Metasociology

En el ejemplo del problema wom, dos personas cometieron la misma falta. Solo recibió una sanción quien la reconoció. Si se endurecen las sanciones a partir de los resultados de una investigación, ¿quién reconocerá su falta, quién la negará y quién guardará silencio? De esas respuestas puede depender qué hechos queden registrados.

Supongamos que ahora menos personas admiten sus faltas. Puede que quienes se quedaron se muestren más reservados o que se hayan marchado quienes antes reconocían sus faltas sin reparos. Al estudiar quién se quedó y cómo cambió lo que decía, podemos revisar un supuesto de la primera línea de investigación. ¿De verdad sigue siendo igual de probable que una persona admita su falta?

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.es.md) · [El problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md) · [Temas de wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.es.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.es.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.es.md) · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.es.md) · **Words & Conditions**

[Registro de edición y revisión](RESEARCH.md#es)

## Plan de investigación

[Principios para analizar los juicios intuitivos](RESEARCH.md#principles-es) · [Distinción entre la perspectiva de quien investiga y la evidencia científica](RESEARCH.md#perspective-es)

Por ejemplo, ¿cómo podemos distinguir los cambios en lo que se dice ante distintos públicos de los cambios en lo que luego recuerda quien habló?

- [Q01 · Responsabilidad, castigo y comunidad](INDEX.es.md#q01)
- [Q02 · Interacciones entre grupos](INDEX.es.md#q02)
- [Q03 · Evaluación de los enunciados y prioridades morales](INDEX.es.md#q03)
- [Q04 · Menciones y personas encuestadas](INDEX.es.md#q04)

En una encuesta, las menciones de dos acontecimientos suman 643. El intervalo de personas que pudo mencionarlos depende del tratamiento de las coincidencias y del orden de mención. [**¿Cuántas personas mencionaron al menos un acontecimiento?**](MENTIONS.md#es) · [Alcance de la revisión](MENTIONS.md#review-es)

## Comprobaciones

```sh
python -I -B tools/check_public.py
python -I -B tools/check_mentions.py
```

La comprobación local abarca los enlaces entre documentos en cinco idiomas, los identificadores de las preguntas y el formato del registro de evidencias. La exactitud de las traducciones y la validez de las hipótesis requieren una revisión aparte.

[documents.tsv](documents.tsv) · [questions.tsv](questions.tsv) · [evidence.tsv](evidence.tsv)

## Registro de investigación

<details>
<summary>Redacción y revisión de los documentos iniciales</summary>

La persona responsable de la investigación eligió el nombre y la orientación del estudio. OpenAI Codex `gpt-6.3-astra` (`ultra`) elaboró y comprobó la documentación inicial en cinco idiomas, el índice y el código de verificación. Otra sesión con la misma configuración propuso nombres en inglés. La revisión humana de las traducciones está pendiente. Otra sesión de OpenAI Codex `gpt-6.3-astra` (`ultra`) revisó la documentación y las comprobaciones de la primera versión propuesta para publicación.

</details>
