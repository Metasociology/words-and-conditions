# Words & Conditions · 말이 되는 조건

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## 인간은 어떤 조건에서 무엇을 말하는가

*언어적 표현에 작용하는 심리적 기제와 사회적 환경*

**누구 앞에서 어떤 말을 하는지에 따라 무엇이 기록에 남고 무엇이 빠질까?**

누가 누구에게 어떤 상황에서 한 말인지, 그 말이 어떤 과정을 거쳐 기록에 남았는지 살핀다. 사람이 말하고 쓰는 내용에는 개인의 심리와 사회적 환경이 함께 작용한다는 가설에서 출발한다.

인류가 남긴 구술과 증언, 법과 제도에 관한 기록, 문학 작품과 종교 문헌, 역사 서술, 언론 보도와 온라인 대화가 모두 연구 대상이다. 이런 기록으로 인간의 행동과 사회의 변화를 어디까지 설명할 수 있을까?

[연구 질문](INDEX.ko.md) · [연구 기록](RESEARCH.md#ko) · [기여 방법](CONTRIBUTING.md#ko) · [인용](CITATION.cff) · [이용 조건](LICENSING.md#ko)

<a id="metasociology-연구-프로그램--44"></a>

## Metasociology의 네 번째 갈래

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ko.md) · [wom 문제](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md) · [wom-research의 꼭지별 안내](https://github.com/Metasociology/wom-research/blob/main/INDEX.ko.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ko.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.ko.md) · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.ko.md) · **Words & Conditions**

[연구 간 연결과 편집·검토 범위](RESEARCH.md#ko)

## 연구 계획

[직관적 판단을 분석하는 원칙](RESEARCH.md#principles-ko) · [연구자의 관점과 연구 근거의 구분](RESEARCH.md#perspective-ko)

가령 듣는 사람에 따라 말이 달라진 경우와 말한 사람이 나중에 그 일을 다르게 기억하는 경우를 어떻게 구별할 수 있을까?

- [Q01 · 책임·처벌·공동체](INDEX.ko.md#q01)
- [Q02 · 집단 간 상호작용](INDEX.ko.md#q02)
- [Q03 · 발언의 가치와 판단 기준](INDEX.ko.md#q03)
- [Q04 · 언급 수와 응답자 수](INDEX.ko.md#q04)

한 조사에서 두 사건의 언급 수를 더하면 643건이다. 응답자 수로 읽을 수 있는 범위는 중복 처리와 응답 순서에 따라 달라진다. [**두 사건 중 하나라도 언급한 사람은 몇 명일까?**](MENTIONS.md#ko) · [검토 범위](MENTIONS.md#review-ko)

## 검사

```sh
python -I -B tools/check_public.py
python -I -B tools/check_mentions.py
```

로컬 검사는 다섯 언어판의 문서 연결, 질문 ID와 근거표의 형식을 확인한다. 번역의 정확성이나 가설의 타당성은 따로 검토한다.

[documents.tsv](documents.tsv) · [questions.tsv](questions.tsv) · [evidence.tsv](evidence.tsv)

## 연구 기록

연구자가 이름과 연구 방향을 정했다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 최초 공개 문서와 다섯 언어판, 색인, 검사 코드를 작성하고 자체 점검했다. 같은 설정의 이름 제안 보조 세션이 영문 후보를 제시했다. 사람의 번역 감수는 아직 받지 않았다. 별도 OpenAI Codex `gpt-6.3-astra` (`ultra`) 세션이 초기 공개 후보의 문서와 검사 절차를 검토했다.
