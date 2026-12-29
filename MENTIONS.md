# Mentions and respondents

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 두 사건 중 하나라도 언급한 사람은 몇 명일까?

[Words & Conditions](README.md) · [Q04](INDEX.md#q04) · [근거표](evidence.tsv) · [연구 기록](RESEARCH.md#ko) · [이용 조건](LICENSING.md#ko)

두 사건의 언급 수는 합쳐서 **643건**이다. 사건별로 한 사람을 한 번씩만 셌다고 가정하면, 적어도 하나를 언급한 사람은 **367–643명**이다. 첫 번째 응답에서 같은 사람을 두 사건에 동시에 넣지 않았다면 범위는 **412–643명**으로 좁아진다. 원표만으로 실제 인원은 확정할 수 없다.

**문헌**

Howard Schuman & Jacqueline Scott (1989). Generations and Collective Memories. American Sociological Review 54, 359–381. 362–363쪽, 표 1, 주 2–5.

[계산 자료](mentions.tsv) · [재현 코드](tools/check_mentions.py) · [검토 범위](#review-ko)

### 조사에서 센 것

Schuman과 Scott은 1985년 미국 성인을 대상으로 전화 확률표본조사를 실시했다. 지난 50년 동안 특히 중요하다고 생각하는 국내외 사건이나 변화 한두 가지를 꼽게 하고, 이유를 따로 물었다. 이 논문은 첫 번째와 두 번째 언급을 나눠 실었기 때문에 집계에서 사람 수를 어디까지 알 수 있는지 검토하기에 적합하다. 아래 두 행은 같은 조사에서 나왔다.

참여자 1410명 중 이 질문에서 아무 사건도 말하지 않은 157명을 제외한 1253명이 비율의 분모다. 무언급을 조사 거절이나 기억 실패로 판정할 근거는 없다.

| 사건 | 첫 번째 | 두 번째 | 합계 | 1253명 기준 |
|---|---:|---:|---:|---:|
| 제2차 세계대전 | 267 | 100 | 367 | 29.3% |
| 베트남 전쟁 | 145 | 131 | 276 | 22.0% |

### 인원수를 계산하는 조건

두 사건을 모두 언급한 사람 수를 t라고 하자. 한 사람을 사건마다 한 번만 센다면 적어도 하나를 언급한 사람은 367 + 276 − t명이다. t는 0명부터 276명까지 가능하다. 같은 사람을 같은 사건 안에서도 중복 집계했다면 이 계산을 적용할 수 없다.

**수정한 전제.** 처음에는 첫 번째와 두 번째 응답 각각에 사건 코드 하나만 붙는다고 가정했다. 이 표에서는 첫 번째 자리에서 두 사건에 모두 들어간 사람이 없다는 조건만 더해도 충분하다. 첫 번째에 이미 267 + 145 = 412명이 구별된다. 두 번째에 두 사건 코드를 함께 허용해도 이 하한은 유지된다. 다른 사건의 코드까지 제한할 필요도 없다.

첫 번째 자리에서 정확히 한 사람이 두 사건에 모두 들어가고 두 번째 자리에서는 그런 사람이 없다면 411명도 가능하다. 반대로 첫 번째에는 없고 두 번째에 정확히 한 명이 두 사건에 함께 들어갔다면 413–642명이다. 이들은 가정별 계산이다. 실제 코딩 규칙이나 중복 인원을 관측한 결과가 아니다.

### 재현과 해석

첫 번째와 두 번째 자리에서 두 사건에 함께 집계된 인원을 각각 k와 w로 둔다. 자리를 바꿔 두 사건을 하나씩 언급한 사람은 두 방향으로 나뉜다. 각 방향의 최댓값은 두 칸에서 이미 함께 집계된 인원을 뺀 뒤 남은 수 중 작은 쪽이다.

순서대로 x는 제2차 세계대전을 먼저 언급한 뒤 베트남 전쟁을 언급한 사람 수이고, y는 그 반대 순서의 인원이다.

```text
0 ≤ k ≤ 145    0 ≤ w ≤ 100
0 ≤ x ≤ min(267 − k, 131 − w)
0 ≤ y ≤ min(100 − w, 145 − k)
t = k + w + x + y
```

각 방향에서 0부터 해당 상한까지 가능하다. 나머지는 한 사건만 언급한 사람으로 채울 수 있고 두 사건 합계가 조사 분모보다 작아 인원도 충분하다. 저장소 루트에서 아래 명령을 실행하면 분모와 두 비율, 가능한 정수 범위와 경계 사례를 확인할 수 있다.

```sh
python -I -B tools/check_mentions.py
```

<a name="review-ko"></a>

### 검토와 한계

언급 순서가 중요도 순위인지는 알 수 없다. 직접 겪은 일과 전해 들은 일 모두 응답할 수 있었다. 정확한 기억을 검사한 결과로 해석하거나, 두 행만으로 세대 차이의 원인을 판단할 수 없다. 실제 인원을 정하려면 사건별 중복 처리 규칙과 두 사건을 함께 언급한 사람 수가 필요하다.

OpenAI Codex `gpt-6.3-astra`의 연구 담당이 원문 대조와 수치 정리(`high`), 조건별 계산·수정·다섯 언어 편집과 자체검사(`ultra`)를 맡았다. Anthropic Claude Code `claude-opus-5-6`(`high`)가 첫 번째 자리의 조건을 지적했다. 별도 OpenAI Codex `gpt-6.3-astra`(`ultra`) 검토자가 앞선 집계와 수정된 조건을 대조했다. 이 검토는 개인별 자료의 재분석이나 다섯 언어의 사람 감수를 포함하지 않는다. 연구 질문은 열려 있으며 명제 채택은 연구자가 결정한다.

<a name="en"></a>

## English · How many people mentioned at least one event?

[Words & Conditions](README.en.md) · [Q04](INDEX.en.md#q04) · [Evidence](evidence.tsv) · [Research record](RESEARCH.md#en) · [Licensing](LICENSING.md#en)

The two counts add up to **643 mentions**. If each person counts at most once per event, **367–643 people** mentioned at least one. If nobody was counted under both events in the first position, the range narrows to **412–643 people**. The table does not identify the exact number.

**Source**

Howard Schuman & Jacqueline Scott (1989). Generations and Collective Memories. American Sociological Review 54, 359–381. pp. 362–363, Table 1, notes 2–5.

[Input data](mentions.tsv) · [Reproduction code](tools/check_mentions.py) · [Scope of review](#review-en)

### What the survey counted

In 1985, Schuman and Scott surveyed a probability sample of adults in the United States by telephone. They asked for one or two especially important national or international events or changes over the previous 50 years. They asked separately about the reasons for each choice. The distinction between first and second mentions makes this a useful study of what totals reveal about people. Both rows come from the same survey.

Of 1410 participants, 157 named no event in response to this question. The percentages use the remaining 1253 as their denominator. We cannot infer from the absence of a mention that these respondents refused the survey or failed to remember an event.

| Event | First | Second | Combined | Percentage of 1253 |
|---|---:|---:|---:|---:|
| World War II | 267 | 100 | 367 | 29.3% |
| Vietnam War | 145 | 131 | 276 | 22.0% |

### What the bounds assume

Let t count people who mentioned both events. Counting each person at most once per event, the number who mentioned either or both is 367 + 276 − t. The overlap t can range from 0 to 276. If the counts include repeated mentions of the same event by the same person, this calculation does not apply.

**Revised assumption.** Our initial calculation allowed just one event code in each of the two positions. For these totals it suffices to exclude overlap between the two events in the first position. That position alone then accounts for 267 + 145 = 412 distinct people. The lower bound holds even if a response in the second position can receive both codes. Codes for other events need no restriction.

If exactly one person was counted under both events in the first position and nobody did in the second, 411 people would be possible. With no such overlap in the first position and exactly one in the second, the range is 413–642. These are conditional calculations. We do not know the actual coding rule or overlap.

### Reproduction and interpretation

Let k and w count people assigned to both events in the first and second positions, respectively. People who mentioned the two events in different positions can do so in either order. For each order, the smaller remaining cell count after removing same-position overlaps sets the upper bound.

Here x counts those who named World War II first and the Vietnam War second. The reverse order gives y.

```text
0 ≤ k ≤ 145    0 ≤ w ≤ 100
0 ≤ x ≤ min(267 − k, 131 − w)
0 ≤ y ≤ min(100 − w, 145 − k)
t = k + w + x + y
```

Each cross-position count can range from 0 to its bound. The remaining counts can be assigned to people mentioning only one of the two events. There are enough respondents because the sum of the two totals is smaller than the survey base. From the repository root, run the following command to check the denominator, both percentages, the attainable integers and the boundary cases.

```sh
python -I -B tools/check_mentions.py
```

<a name="review-en"></a>

### Review and limits

Mention order need not rank importance. People could name events they experienced or learned about from others. These responses do not measure recall accuracy, and the two rows cannot establish the cause of generational differences. The exact count requires the rule for repeated mentions within each event and the number of people who mentioned both.

The research session used OpenAI Codex `gpt-6.3-astra` for source checks and extraction (`high`), then for conditional calculations, revision, editing in five languages and self-checks (`ultra`). Anthropic Claude Code `claude-opus-5-6` (`high`) flagged the first-position assumption. A separate OpenAI Codex `gpt-6.3-astra` reviewer (`ultra`) checked the earlier tabulation and the revised conditions. That review did not include reanalysis of individual responses or human review of the translations. The question remains open. The researcher decides which propositions to adopt.

<a name="ja"></a>

## 日本語 · 少なくとも一方を挙げた人は何人か

[Words & Conditions](README.ja.md) · [Q04](INDEX.ja.md#q04) · [根拠一覧](evidence.tsv) · [研究記録](RESEARCH.md#ja) · [利用条件](LICENSING.md#ja)

二つの出来事への言及は合計**643件**である。一つの出来事につき同じ人を一度だけ数えたとすると、少なくとも一方を挙げたのは**367–643人**である。最初の回答で同じ人が両方の出来事に計上されていなければ、**412–643人**に絞られる。表だけでは実際の人数は確定できない。

**文献**

Howard Schuman & Jacqueline Scott (1989). Generations and Collective Memories. American Sociological Review 54, 359–381. 362–363頁、表1、注2–5.

[計算用データ](mentions.tsv) · [再現コード](tools/check_mentions.py) · [検討の範囲](#review-ja)

### 調査で数えたもの

Schuman と Scott は1985年に米国の成人を確率抽出し、電話調査を行った。過去50年間に国内外で起きた特に重要な出来事や変化を一つか二つ挙げてもらい、その理由を別に尋ねた。最初と二番目の言及が区別されているため、集計から人数をどこまで特定できるかを検討するのに適している。二つの行は同じ調査に基づく。

参加者1410人のうち、この質問で何も挙げなかった157人を除く1253人が割合の分母である。何も挙げなかったことだけから、調査への回答を拒んだとも、思い出せなかったとも判断できない。

| 出来事 | 最初 | 二番目 | 合計 | 1253人に占める割合 |
|---|---:|---:|---:|---:|
| 第二次世界大戦 | 267 | 100 | 367 | 29.3% |
| ベトナム戦争 | 145 | 131 | 276 | 22.0% |

### 人数の範囲を求める前提

両方を挙げた人数を t とする。出来事ごとに一人一回まで数える場合、少なくとも一方を挙げた人数は 367 + 276 − t となる。t の範囲は0人から276人である。同じ人による同一の出来事への言及が重複して集計されていれば、この計算は使えない。

**前提の修正。** 当初は最初と二番目の回答にそれぞれ一つのコードしか付かないと仮定した。この表では、最初の回答で同じ人をこの二つの出来事に重複して計上しないという条件を加えれば十分である。最初の回答だけで 267 + 145 = 412 人が区別できる。二番目の回答に両方のコードが付き得る場合でも下限は変わらない。他の出来事のコードまで制限する必要はない。

最初の回答で両方に計上された人がちょうど一人で、二番目にはいなければ、411人も可能である。逆に最初にはおらず二番目にちょうど一人いれば、範囲は413–642人となる。いずれも条件付きの計算であり、実際のコーディング規則と重複人数は未確認である。

### 再現と解釈

最初の回答で両方に計上された人数を k、二番目の回答で両方に計上された人数を w とする。二つの出来事を別々の回答で挙げる順序は二通りある。それぞれの順序で、同じ順位での重複を引いた後の二つの欄のうち、小さい方が上限になる。

x は第二次世界大戦、ベトナム戦争の順に挙げた人数、y は逆の順に挙げた人数である。

```text
0 ≤ k ≤ 145    0 ≤ w ≤ 100
0 ≤ x ≤ min(267 − k, 131 − w)
0 ≤ y ≤ min(100 − w, 145 − k)
t = k + w + x + y
```

順序ごとに0からその上限までの人数を取り得る。残りは二つのうち一方だけを挙げた人に割り当てられる。二つの合計を足しても分母より小さいので人数は足りる。リポジトリのルートで次のコマンドを実行すると、分母、二つの割合、取り得る整数と境界条件を確認できる。

```sh
python -I -B tools/check_mentions.py
```

<a name="review-ja"></a>

### 検討の範囲と限界

言及順が重要度の順位を示すとは限らない。直接体験したことも人から聞いたことも挙げられる。記憶の正確さを測った結果とはいえず、二つの行から世代差の原因も特定できない。正確な人数を求めるには、出来事ごとの重複処理の規則と両方を挙げた人数が必要である。

研究担当は OpenAI Codex `gpt-6.3-astra` で原典の照合と数値の整理（`high`）、条件別の計算、修正、五言語の編集と自己点検（`ultra`）を行った。Anthropic Claude Code `claude-opus-5-6`（`high`）が最初の回答に関する前提を指摘した。別の OpenAI Codex `gpt-6.3-astra`（`ultra`）の検討担当が先の集計と修正後の条件を照合した。個票の再分析と人による翻訳の監修はこの検討に含まれない。問いは未決であり、命題の採否は研究者が決める。

<a name="es"></a>

## Español · ¿Cuántas personas mencionaron al menos un acontecimiento?

[Words & Conditions](README.es.md) · [Q04](INDEX.es.md#q04) · [Registro de evidencias](evidence.tsv) · [Registro de investigación](RESEARCH.md#es) · [Licencias](LICENSING.md#es)

Las dos filas suman **643 menciones**. Si se cuenta a cada persona como máximo una vez por acontecimiento, **entre 367 y 643 personas** mencionaron al menos uno. Si nadie figura en ambos acontecimientos en la primera posición, el intervalo se reduce a **entre 412 y 643 personas**. La tabla no permite precisar la cifra real.

**Fuente**

Howard Schuman & Jacqueline Scott (1989). Generations and Collective Memories. American Sociological Review 54, 359–381. pp. 362–363, tabla 1, notas 2–5.

[Datos de cálculo](mentions.tsv) · [Código de reproducción](tools/check_mentions.py) · [Alcance de la revisión](#review-es)

### Qué se contó en la encuesta

En 1985, Schuman y Scott realizaron una encuesta telefónica a una muestra probabilística de adultos de Estados Unidos. Les pidieron que mencionaran uno o dos acontecimientos o cambios nacionales o internacionales de especial importancia durante los 50 años anteriores. Preguntaron por separado los motivos de la elección. El desglose por primera y segunda mención permite examinar qué se puede saber sobre el número de personas a partir de los totales. Las dos filas proceden de la misma encuesta.

De las 1410 personas participantes, 157 no mencionaron ningún acontecimiento al responder a esta pregunta. El denominador de los porcentajes es de 1253 personas. La ausencia de menciones no permite concluir que alguien se negara a participar en la encuesta o que no recordara ningún acontecimiento.

| Acontecimiento | Primera mención | Segunda mención | Total | Porcentaje sobre 1253 |
|---|---:|---:|---:|---:|
| Segunda Guerra Mundial | 267 | 100 | 367 | 29,3% |
| Guerra de Vietnam | 145 | 131 | 276 | 22,0% |

### Supuestos del cálculo

Sea t el número de personas que mencionaron ambos acontecimientos. Si cada persona cuenta como máximo una vez por acontecimiento, el número de quienes mencionaron al menos uno es 367 + 276 − t. El valor de t puede ir de 0 a 276. El cálculo no se aplica si se contabilizaron varias veces las menciones de un mismo acontecimiento por la misma persona.

**Revisión del supuesto.** Inicialmente se admitía un solo código de acontecimiento en cada posición. Para estos totales basta con que nadie figure en ambos acontecimientos en la primera posición. Solo en ella ya se distinguen 267 + 145 = 412 personas. El límite inferior se mantiene aunque la segunda respuesta pueda recibir ambos códigos. No hace falta restringir los códigos de otros acontecimientos.

Si exactamente una persona figurase en ambos acontecimientos en la primera posición y ninguna en la segunda, serían posibles 411 personas. Sin coincidencias en la primera y con una sola en la segunda, el intervalo sería de 413 a 642 personas. Son cálculos condicionales. Se desconocen la regla de codificación aplicada y el solapamiento real.

### Reproducción e interpretación

Sean k y w los números de personas que figuran en ambos acontecimientos en la primera y la segunda posición, respectivamente. Quienes mencionaron los dos en posiciones distintas pudieron hacerlo en dos órdenes. Para cada orden, el límite superior es el menor de los dos recuentos restantes tras descontar las coincidencias en una misma posición.

La variable x cuenta a quienes mencionaron primero la Segunda Guerra Mundial y después la guerra de Vietnam. La variable y corresponde al orden inverso.

```text
0 ≤ k ≤ 145    0 ≤ w ≤ 100
0 ≤ x ≤ min(267 − k, 131 − w)
0 ≤ y ≤ min(100 − w, 145 − k)
t = k + w + x + y
```

Cada recuento cruzado puede ir de 0 a su límite superior. Los casos restantes se pueden asignar a personas que solo mencionaron uno de los dos acontecimientos. Hay suficientes personas porque la suma de los totales es inferior al denominador. Este comando, ejecutado en la raíz del repositorio, comprueba el denominador, los dos porcentajes, los valores enteros posibles y los casos límite.

```sh
python -I -B tools/check_mentions.py
```

<a name="review-es"></a>

### Alcance de la revisión y límites

El orden de mención no necesariamente refleja la importancia relativa. Era posible mencionar experiencias propias o hechos conocidos por terceros. Las respuestas no miden la exactitud del recuerdo y las dos filas no permiten establecer las causas de las diferencias generacionales. Para conocer la cifra exacta se necesitan la regla de recuento de menciones repetidas de cada acontecimiento y el número de personas que mencionaron ambos.

La sesión de investigación utilizó OpenAI Codex `gpt-6.3-astra` para el cotejo de la fuente y la extracción de cifras (`high`), así como para los cálculos condicionales, la corrección, la edición en cinco idiomas y las comprobaciones propias (`ultra`). Anthropic Claude Code `claude-opus-5-6` (`high`) señaló el supuesto acerca de la primera posición. Otra sesión de OpenAI Codex `gpt-6.3-astra` (`ultra`) comprobó la tabulación anterior y las condiciones revisadas. Esa revisión no incluyó un nuevo análisis de las respuestas individuales ni una revisión humana de las traducciones. La pregunta sigue abierta. La persona responsable de la investigación decide qué proposiciones adoptar.

<a name="pt-br"></a>

## Português (Brasil) · Quantas pessoas citaram pelo menos um acontecimento?

[Words & Conditions](README.pt-BR.md) · [Q04](INDEX.pt-BR.md#q04) · [Registro de evidências](evidence.tsv) · [Registro da pesquisa](RESEARCH.md#pt-br) · [Licenças](LICENSING.md#pt-br)

As duas linhas somam **643 menções**. Se cada pessoa for contada no máximo uma vez por acontecimento, **entre 367 e 643 pessoas** citaram pelo menos um deles. Se ninguém tiver sido contado nos dois acontecimentos na primeira posição, o intervalo passa a ser de **412 a 643 pessoas**. A tabela não permite determinar o número exato.

**Fonte**

Howard Schuman & Jacqueline Scott (1989). Generations and Collective Memories. American Sociological Review 54, 359–381. pp. 362–363, tabela 1, notas 2–5.

[Dados de cálculo](mentions.tsv) · [Código de reprodução](tools/check_mentions.py) · [Escopo da revisão](#review-pt-br)

### O que a pesquisa contabilizou

Em 1985, Schuman e Scott realizaram uma pesquisa por telefone com uma amostra probabilística de adultos dos Estados Unidos. Pediram que cada pessoa citasse um ou dois acontecimentos ou mudanças de especial importância no país ou no mundo nos 50 anos anteriores. Os motivos da escolha foram perguntados separadamente. A distinção entre a primeira e a segunda menção permite examinar o que os totais revelam sobre o número de pessoas. As duas linhas vêm da mesma pesquisa.

Das 1410 pessoas entrevistadas, 157 não citaram nenhum acontecimento nessa pergunta. As outras 1253 formam o denominador dos percentuais. A ausência de menções não permite concluir que a pessoa se recusou a participar da pesquisa ou não se lembrou de nenhum acontecimento.

| Acontecimento | Primeira menção | Segunda menção | Total | Percentual sobre 1253 |
|---|---:|---:|---:|---:|
| Segunda Guerra Mundial | 267 | 100 | 367 | 29,3% |
| Guerra do Vietnã | 145 | 131 | 276 | 22,0% |

### Premissas do cálculo

Seja t o número de pessoas que citaram ambos os acontecimentos. Se cada pessoa contar no máximo uma vez por acontecimento, o número de pessoas que citaram pelo menos um deles será 367 + 276 − t. O valor de t pode variar de 0 a 276. O cálculo não se aplica se as menções de uma mesma pessoa ao mesmo acontecimento tiverem sido contadas mais de uma vez.

**Revisão da premissa.** Inicialmente admitimos apenas um código de acontecimento por posição. Para esses totais, basta que ninguém seja contado nos dois acontecimentos na primeira posição. Só nessa posição já se distinguem 267 + 145 = 412 pessoas. O limite inferior continua válido mesmo que a segunda resposta possa receber os dois códigos. Não é preciso restringir os códigos dos demais acontecimentos.

Se exatamente uma pessoa entrasse nos dois acontecimentos na primeira posição e nenhuma na segunda, um total de 411 pessoas seria possível. Sem sobreposição na primeira posição e com exatamente uma pessoa em comum na segunda, o intervalo seria de 413 a 642 pessoas. São cálculos condicionais. A regra de codificação efetivamente usada e a sobreposição observada permanecem desconhecidas.

### Reprodução e interpretação

Sejam k e w os números de pessoas contabilizadas nos dois acontecimentos na primeira e na segunda posição, respectivamente. Quem citou os dois em posições diferentes pôde fazê-lo em duas ordens. Para cada ordem, o limite superior é a menor das duas contagens restantes depois de descontadas as sobreposições na mesma posição.

A variável x conta quem citou primeiro a Segunda Guerra Mundial e depois a Guerra do Vietnã. A variável y corresponde à ordem inversa.

```text
0 ≤ k ≤ 145    0 ≤ w ≤ 100
0 ≤ x ≤ min(267 − k, 131 − w)
0 ≤ y ≤ min(100 − w, 145 − k)
t = k + w + x + y
```

Cada contagem cruzada pode variar de 0 até seu limite. As demais menções podem ser atribuídas a pessoas que citaram apenas um dos dois acontecimentos. Há pessoas suficientes porque a soma dos totais é menor que o denominador. Execute o comando a seguir na raiz do repositório para conferir o denominador, os dois percentuais, os valores inteiros possíveis e os casos extremos.

```sh
python -I -B tools/check_mentions.py
```

<a name="review-pt-br"></a>

### Escopo da revisão e limites

A ordem das menções não indica necessariamente a importância relativa dos acontecimentos. Era possível citar experiências próprias ou fatos conhecidos por meio de outras pessoas. As respostas não medem a exatidão da lembrança e as duas linhas não permitem estabelecer as causas das diferenças entre gerações. Para saber o número exato, são necessários a regra de contagem das menções repetidas a cada acontecimento e o número de pessoas que citaram ambos.

A sessão de pesquisa usou o OpenAI Codex `gpt-6.3-astra` para conferir a fonte e extrair os números (`high`), bem como para os cálculos condicionais, a correção, a edição em cinco idiomas e as verificações próprias (`ultra`). O Anthropic Claude Code `claude-opus-5-6` (`high`) apontou a premissa sobre a primeira posição. Outra sessão do OpenAI Codex `gpt-6.3-astra` (`ultra`) conferiu a tabulação anterior e as condições revistas. Essa revisão não incluiu nova análise das respostas individuais nem revisão humana das traduções. A pergunta continua em aberto. Cabe à pessoa responsável pela pesquisa decidir quais proposições adotar.
