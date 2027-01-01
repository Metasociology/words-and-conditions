# Words & Conditions

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## 人はどのような条件のもとで何を語るのか

**誰の前で何を言うかによって、何が記録に残り、何が抜け落ちるのか？**

まず、誰が誰にどんな状況で語り、その言葉がどのような経緯で記録に残ったのかをたどる。人が何を語り、何を書くかには、本人の心理と社会環境の両方が影響するという仮説から出発する。

人類が残してきた口述記録や証言、法や制度に関する記録、文学作品、宗教文献、歴史叙述、報道、オンラインでのやり取りを幅広く扱う。こうした記録から、人々の行動や社会の変化をどこまで説明できるだろうか。

[研究上の問い](INDEX.ja.md) · [研究記録](RESEARCH.md#ja) · [貢献の手引き](CONTRIBUTING.md#ja) · [引用方法](CITATION.cff) · [利用条件](LICENSING.md#ja)

<a id="metasociology-研究プログラム--44"></a>

## Metasociologyの第四の柱

wom問題の例では、同じ過ちを犯した二人のうち、過ちを認めた人だけが罰を受けた。研究を根拠に罰が重くなれば、誰が過ちを認め、誰が否認し、誰が沈黙するだろうか。それによって、どの出来事が記録に残るかも変わりうる。

過ちを認める人が減ったとしよう。残った人たちが以前より口をつぐむようになったのかもしれない。素直に過ちを認めていた人たちが共同体を去ったのかもしれない。誰が残り、その人たちの発言がどう変わったかを調べると、第一の柱で処罰の記録を読み解く際に置いた仮定を問い直すことができる。人が自分の過ちを認める確率は、本当に以前と変わらないのだろうか。

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ja.md) · [wom問題](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md) · [wom-researchの研究テーマ](https://github.com/Metasociology/wom-research/blob/main/INDEX.ja.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ja.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.ja.md) · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.ja.md) · **Words & Conditions**

[編集・検討の記録](RESEARCH.md#ja)

## 研究計画

[直観的な判断を分析するための原則](RESEARCH.md#principles-ja) · [研究者の視点と研究上の根拠の区別](RESEARCH.md#perspective-ja)

たとえば、聞き手によって話す内容が変わる場合と、話し手が後になって違う内容を思い出す場合をどう区別できるだろうか。

- [Q01 · 責任・処罰・共同体](INDEX.ja.md#q01)
- [Q02 · 集団間の相互作用](INDEX.ja.md#q02)
- [Q03 · 発言の評価と道徳的価値の優先順位](INDEX.ja.md#q03)
- [Q04 · 言及数と回答者数](INDEX.ja.md#q04)

ある調査で二つの出来事への言及を足すと643件になる。回答者数として取り得る範囲は、重複と言及順の扱いによって変わる。[**少なくとも一方を挙げた人は何人か**](MENTIONS.md#ja) · [検討の範囲](MENTIONS.md#review-ja)

## 検査

```sh
python -I -B tools/check_public.py
python -I -B tools/check_mentions.py
```

ローカル検査では五つの言語版の文書間リンク、問いのID、根拠一覧の形式を確認する。訳文の正確さや仮説の妥当性は別途検討を要する。

[documents.tsv](documents.tsv) · [questions.tsv](questions.tsv) · [evidence.tsv](evidence.tsv)

## 研究記録

<details>
<summary>初版の作成と検討</summary>

研究者が名称と研究方針を決定した。OpenAI Codex `gpt-6.3-astra`（`ultra`）が初版の文書と五つの言語版、索引、検査コードを作成し、自己点検を行った。同じ設定の補助セッションが英語名の候補を提案した。翻訳は人による校閲を受けていない。別のOpenAI Codex `gpt-6.3-astra`（`ultra`）セッションが初回公開候補の文書と検査手順を点検した。

</details>
