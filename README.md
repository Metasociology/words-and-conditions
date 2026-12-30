# Words & Conditions · 말이 되는 조건

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## 인간은 어떤 조건에서 무엇을 말하는가

*언어적 표현에 작용하는 심리적 기제와 사회적 환경*

사람은 누구에게, 어디에서, 어떤 조건에서 말하고 쓰는가? 그 조건을 알면 기록에 남은 말로부터 인간의 행동과 사회의 변화를 어디까지 설명할 수 있을까?

인류가 말과 글로 남긴 표현을 연구한다. 구술과 증언, 법과 제도, 문학과 종교 문헌, 역사 서술, 언론과 온라인 대화가 모두 대상이다. 표현하는 사람의 심리적 기제와 표현이 이루어지는 환경이 함께 작용한다는 가설에서 출발한다.

[연구 질문](INDEX.md) · [연구 기록](RESEARCH.md#ko) · [기여 방법](CONTRIBUTING.md#ko) · [인용](CITATION.cff) · [이용 조건](LICENSING.md#ko)

## Metasociology 연구 프로그램 · 4/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · 사회과학 논문의 측정 규칙을 여러 언어로 구현하고 같은 입력에서 결과가 달라지는 조건을 확인한다.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.md) · 판단을 다시 검토할 수 있도록 측정과 추론의 전제, 결론과 근거를 함께 기록하는 언어를 설계한다.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.md) · 논문의 인용 관계와 의미 유사도를 비교하고, 인용 문맥에서 어떤 해석을 뒷받침할 수 있는지 연구한다.
4. **Words & Conditions** · 사람이 말하고 쓰는 방식에 영향을 미치는 심리적·사회적 조건과 그 상호작용을 연구한다.

[연구 간 연결과 편집·검토 범위](RESEARCH.md#ko)

## 연구 계획

[직관적 판단을 분석하는 원칙](RESEARCH.md#principles-ko) · [연구자의 관점과 연구 근거의 구분](RESEARCH.md#perspective-ko)

첫 질문은 청중에 따라 달라지는 표현과 말한 사람이 나중에 기억하는 내용을 어떻게 구별할 수 있는가이다.

- [Q01 · 책임·처벌·공동체](INDEX.md#q01)
- [Q02 · 집단 간 상호작용](INDEX.md#q02)
- [Q03 · 발언의 가치와 판단 기준](INDEX.md#q03)
- [Q04 · 언급 수와 응답자 수](INDEX.md#q04)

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
