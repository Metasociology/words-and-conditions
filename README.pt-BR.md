# Words & Conditions

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## O que dizem os seres humanos e em que condições?

*Mecanismos psicológicos e ambientes sociais que moldam a expressão linguística*

Quem fala ou escreve, a quem se dirige, onde e em que condições? Conhecendo essas condições, até que ponto podemos explicar a ação humana e a mudança social a partir das palavras que ficaram registradas?

O estudo abrange relatos e tradições orais, textos jurídicos e institucionais, obras literárias, escritos religiosos, narrativas históricas, jornalismo e interações on-line ao longo da história da humanidade. Partimos da hipótese de que os mecanismos psicológicos de quem se expressa e as condições do ambiente atuam em conjunto na formação do que se diz e se escreve.

[Perguntas de pesquisa](INDEX.pt-BR.md) · [Registro da pesquisa](RESEARCH.md#pt-br) · [Como contribuir](CONTRIBUTING.md#pt-br) · [Como citar](CITATION.cff) · [Licenças](LICENSING.md#pt-br)

## Programa de pesquisa Metasociology · 4/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.pt-BR.md) · Implementar em várias linguagens as regras de mensuração de artigos de ciências sociais e identificar quando os mesmos dados geram resultados diferentes.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.pt-BR.md) · Projetar uma linguagem que registre os pressupostos da mensuração e da inferência junto com as conclusões e seus fundamentos para permitir a revisão do raciocínio.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.pt-BR.md) · Comparar as relações de citação entre artigos com sua semelhança semântica e examinar quais interpretações o contexto de uma citação sustenta.
4. **Words & Conditions** · Investigar como interagem as condições psicológicas e sociais que influenciam a maneira de falar e escrever.

[Relações entre os estudos e alcance da revisão editorial](RESEARCH.md#pt-br)

## Plano de pesquisa

[Princípios para analisar julgamentos intuitivos](RESEARCH.md#principles-pt-br) · [Distinção entre a perspectiva de quem pesquisa e as evidências da pesquisa](RESEARCH.md#perspective-pt-br)

A primeira pergunta é como distinguir as mudanças no que se diz a diferentes públicos das mudanças no que a pessoa que falou recorda mais tarde.

- [Q01 · Responsabilidade, punição e comunidade](INDEX.pt-BR.md#q01)
- [Q02 · Interações entre grupos](INDEX.pt-BR.md#q02)
- [Q03 · Avaliação de enunciados e prioridades morais](INDEX.pt-BR.md#q03)
- [Q04 · Menções e pessoas entrevistadas](INDEX.pt-BR.md#q04)

Em uma pesquisa, as menções a dois acontecimentos somam 643. O intervalo possível de pessoas depende de como se consideram as sobreposições e a ordem das menções. [**Quantas pessoas citaram pelo menos um acontecimento?**](MENTIONS.md#pt-br) · [Escopo da revisão](MENTIONS.md#review-pt-br)

## Verificações

```sh
python -I -B tools/check_public.py
python -I -B tools/check_mentions.py
```

A verificação local abrange os links entre os documentos nos cinco idiomas, os identificadores das perguntas e o formato do registro de evidências. A precisão das traduções e a validade das hipóteses exigem avaliação separada.

[documents.tsv](documents.tsv) · [questions.tsv](questions.tsv) · [evidence.tsv](evidence.tsv)

## Registro da pesquisa

A pessoa responsável pela pesquisa escolheu o nome e a orientação do estudo. O OpenAI Codex `gpt-6.3-astra` (`ultra`) elaborou e verificou a documentação inicial em cinco idiomas, o índice e o código de verificação. Outra sessão com a mesma configuração sugeriu nomes em inglês. A revisão das traduções por pessoas está pendente. Uma sessão separada do OpenAI Codex `gpt-6.3-astra` (`ultra`) revisou os documentos e os procedimentos de verificação da versão inicial proposta para publicação.
