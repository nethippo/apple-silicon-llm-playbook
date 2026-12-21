**한국어** · [English](README.md)

# Apple Silicon 로컬 LLM 실전 가이드

Mac에서 로컬 모델 하나를 실행하고 Hermes에 연결하는 방법을 정리했습니다. 설치부터 시작하거나, 이미 운영 중인 환경에서 느린 응답과 한국어 품질 문제를 진단할 수 있습니다.

## 주요 실험 결과

같은 문서에서 마지막 요청만 바꿨을 때 입력 5,636토큰 중 4,096토큰을 재사용했습니다. 두 쌍의 응답 완료 시간 중앙값은 **3.375초에서 1.208초로 64.2% 단축**됐습니다. 동일한 캐시 정책에서 처음 처리한 경우와 재사용한 경우를 비교한 결과입니다.

![동일한 문서의 최초 요청과 후속 요청 완료 시간 비교](assets/ko/cache-latency.svg)

[입력 길이와 첫 토큰](docs/ko/06-context-and-cache.md) · [첫 본문과 응답 완료](docs/ko/04-measure-baseline.md) · [MTP와 DFlash2](docs/ko/05-inference-tuning.md) · [한국어 교정 대기](docs/ko/07-korean-optimization.md)

## 목적별 읽기 순서

- **처음 설치하는 경우:** [LM Studio와 대화 모델 하나](docs/ko/01-install-stack.md)로 시작합니다. Telegram 연결은 선택 사항입니다.
- **응답이 느린 경우:** [첫 토큰과 첫 본문의 차이](docs/ko/04-measure-baseline.md)를 확인한 뒤 [가속 방식](docs/ko/05-inference-tuning.md)을 비교합니다.
- **한국어 표현이 어색하거나 답변이 누락되는 경우:** [한국어 교정과 원문 보존](docs/ko/07-korean-optimization.md)에서 대조 예시를 확인합니다.

## 모델 연결과 응답 경로

[![로컬 모델 공유, 별도 모델, 선택적 클라우드 경로](assets/ko/local-stack.svg)](assets/ko/local-stack.png)

[벡터 도면](assets/ko/local-stack.svg) · [고해상도 투명 PNG](assets/ko/local-stack.png) · [English diagram](assets/en/local-stack.svg)

통합 메모리 64 GiB를 갖춘 Mac Studio M4 Max의 구성입니다. 실선은 주 응답 경로, 점선은 조건부 판단, 회색 파선은 아직 로드하지 않은 모델을 표시합니다. 데이터를 장비 안에서만 처리하려면 클라우드와 외부 메신저를 연결하지 않습니다.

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

## 모델 없이 결과 검산하기

저장소 최상위 폴더에서 Python 3.9 이상으로 다음 명령을 실행합니다. 인터넷 연결이나 API 키 없이 합성 시험 71행과 별도 교정 관측값, 차트 및 한영 문서를 검증합니다.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
python3 -B scripts/reproduce.py --check
python3 -B scripts/check_docs.py --check
```

[실험 조건](data/cases.json) · [CSV](data/runs.csv) · [집계 결과](data/summary.json)

실험은 Mac 한 대에서 진행했습니다. 모델 가중치와 운영용 플러그인, 실제 대화 기록은 포함하지 않았습니다. 새 Mac에서 처음부터 설치하는 절차는 별도로 시험하지 않았습니다.
