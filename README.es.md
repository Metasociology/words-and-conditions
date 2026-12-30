# Words & Conditions

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## ¿Qué dicen los seres humanos y en qué condiciones?

*Mecanismos psicológicos y entornos sociales que configuran la expresión lingüística*

¿Quién habla o escribe, a quién se dirige, dónde y en qué condiciones? Si conocemos esas condiciones, ¿hasta qué punto podemos explicar la acción humana y el cambio social a partir de las palabras que han quedado registradas?

El estudio abarca testimonios y tradiciones orales, textos jurídicos e institucionales, obras literarias, escritos religiosos, relatos históricos, periodismo e intercambios en línea a lo largo de la historia de la humanidad. Partimos de la hipótesis de que los mecanismos psicológicos de quien se expresa y las condiciones de su entorno configuran conjuntamente lo que dice y escribe.

[Preguntas de investigación](INDEX.es.md) · [Registro de investigación](RESEARCH.md#es) · [Cómo contribuir](CONTRIBUTING.md#es) · [Cómo citar](CITATION.cff) · [Licencias](LICENSING.md#es)

## Programa de investigación Metasociology · 4/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.es.md) · Reproducir en varios lenguajes las reglas de medición de artículos de ciencias sociales e identificar cuándo los mismos datos producen resultados distintos.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.es.md) · Diseñar un lenguaje que permita revisar el razonamiento al registrar los supuestos de la medición y la inferencia junto con las conclusiones y sus fundamentos.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.es.md) · Comparar las relaciones de citación entre artículos con su similitud semántica y examinar qué interpretaciones respalda el contexto de una cita.
4. **Words & Conditions** · Investigar cómo interactúan las condiciones psicológicas y sociales que influyen en la manera de hablar y escribir.

[Relación entre los estudios y alcance de la revisión editorial](RESEARCH.md#es)

## Plan de investigación

[Principios para analizar los juicios intuitivos](RESEARCH.md#principles-es) · [Distinción entre la perspectiva de quien investiga y la evidencia científica](RESEARCH.md#perspective-es)

La primera pregunta es cómo distinguir los cambios en lo que se dice ante distintos públicos de los cambios en lo que después recuerda quien habló.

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

La persona responsable de la investigación eligió el nombre y la orientación del estudio. OpenAI Codex `gpt-6.3-astra` (`ultra`) elaboró y comprobó la documentación inicial en cinco idiomas, el índice y el código de verificación. Otra sesión con la misma configuración propuso nombres en inglés. La revisión humana de las traducciones está pendiente. Otra sesión de OpenAI Codex `gpt-6.3-astra` (`ultra`) revisó la documentación y las comprobaciones de la primera versión propuesta para publicación.
