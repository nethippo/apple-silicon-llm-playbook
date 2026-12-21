**한국어** · [English](README.md)

# Apple Silicon 로컬 LLM 실전 가이드

처음부터 도면 속 모델을 전부 설치할 필요는 없어요. Mac에서 모델 하나를 골라 짧은 답을 받아 보고, 그 모델을 Hermes에 연결해 볼게요. 이미 쓰고 계신 분이라면 아래에서 지금 겪고 있는 문제부터 골라 보세요.

**같은 자료에서 마지막 질문만 바꾸면 얼마나 빨라질까요?** 한 Mac에서 같은 자료를 두고 질문을 바꿔 봤어요. 입력 5,636토큰 중 4,096토큰을 재사용하자 답변 완료 시간의 중앙값이 **3.375초에서 1.208초로** 줄었어요. 같은 캐시 설정에서 두 쌍만 비교한 결과예요. [어떻게 측정했는지 살펴보세요.](docs/ko/06-context-and-cache.md)

## 어디서 시작할까요?

- **처음 설치한다면** [LM Studio와 모델 하나](docs/ko/01-install-stack.md)부터 시작하세요. Telegram 계정도 나중에 연결해도 돼요.
- **이미 실행 중이라면** [첫 토큰과 실제 본문](docs/ko/04-measure-baseline.md)을 구분하고 [가속 방식](docs/ko/05-inference-tuning.md)을 선택하세요.
- **한국어가 어색하거나 답변이 사라진다면** [한글화와 원문 보존](docs/ko/07-korean-optimization.md)에서 원문과 교정 결과를 비교해 보세요.

## 질문 한 번이 지나가는 길

[![로컬 모델 공유, 별도 모델, 선택적 클라우드 경로](assets/ko/local-stack.svg)](assets/ko/local-stack.png)

[벡터 도면](assets/ko/local-stack.svg) · [고해상도 투명 PNG](assets/ko/local-stack.png) · [English diagram](assets/en/local-stack.svg)

통합 메모리 64 GiB를 갖춘 Mac Studio M4 Max의 구성 예시예요. 먼저 실선을 따라가 보세요. 답변이 오가는 길이에요. 점선은 필요할 때만 쓰는 보조 판단, 회색 파선은 아직 메모리에 올리지 않은 모델을 보여 줘요. 데이터가 Mac을 벗어나면 안 된다면 클라우드와 외부 메신저는 연결하지 마세요.

## 전체 목차

- **01** · [Mac에 로컬 LLM 스택 설치하기](docs/ko/01-install-stack.md)
- **02** · [Hermes Agent 설치와 기본 구성](docs/ko/02-configure-hermes.md)
- **03** · [프로필별 LLM 연결과 검증](docs/ko/03-profiles-and-models.md)
- **04** · [최적화 전 기준 성능 측정](docs/ko/04-measure-baseline.md)
- **05** · [LLM 추론 최적화와 가속기 선택](docs/ko/05-inference-tuning.md)
- **06** · [긴 문맥과 캐시 재사용](docs/ko/06-context-and-cache.md)
- **07** · [한국어 응답 품질과 한글화 최적화](docs/ko/07-korean-optimization.md)
- **08** · [에이전트 판단과 응답 전달 최적화](docs/ko/08-agent-routing.md)
- **09** · [결과 재현과 문제 해결](docs/ko/09-reproduce-and-troubleshoot.md)
- [용어집](docs/ko/glossary.md)
- [측정 데이터 사전](docs/ko/data-dictionary.md)
- [출처와 검증 범위](docs/ko/sources.md)

## 모델 없이 숫자 확인하기

모델을 내려받기 전에 실험 결과부터 확인하고 싶으신가요? 저장소 최상위 폴더에서 Python 3.9 이상으로 아래 명령을 실행해 보세요. 인터넷이나 API 키 없이 합성 시험 71행, 차트와 한영 문서를 확인할 수 있어요.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
python3 -B scripts/reproduce.py --check
python3 -B scripts/check_docs.py --check
```

[실험 조건](data/cases.json) · [CSV](data/runs.csv) · [집계 결과](data/summary.json)

이 자료는 Mac 한 대에서 얻은 결과예요. 모델 가중치, 운영용 플러그인, 실제 대화는 담지 않았어요. 새 Mac에서 처음부터 설치하는 과정은 따로 시험하지 않았어요.
