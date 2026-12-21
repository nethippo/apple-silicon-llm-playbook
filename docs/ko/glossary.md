[English](../en/glossary.md) · [목차](../../README.ko.md) · [이전](09-reproduce-and-troubleshoot.md) · [다음](data-dictionary.md)

# 용어집

처음 보는 용어가 있나요? 여기서 짧게 뜻을 확인하고, 읽던 장으로 돌아가세요. 특히 ‘첫 토큰’과 ‘첫 본문’은 같은 초 단위라도 서로 다른 순간을 가리켜요.

| 용어 | 이 가이드의 의미 |
|---|---|
| 입력 처리 · prefill | 아직 재사용되지 않은 입력을 모델이 처리하는 과정 |
| 디코드 · decode | 다음 토큰을 생성하는 과정. 엔진 속도에 추론 토큰이 포함될 수 있음 |
| 첫 토큰 지연 · TTFT | 요청부터 첫 내용 이벤트까지. 사용자에게 읽을 문장이 있다는 보장은 없음 |
| 첫 가시 본문 · first visible text | API에서 실제 본문을 처음 수신한 때. 단말 도착은 별도 |
| 접두부 재사용 · prefix reuse | 이미 처리한 동일한 앞부분의 계산 상태를 다시 사용 |
| KV 캐시 · key/value cache | 어텐션 계산에서 다시 쓰는 키와 값. 완성 답변을 복사하는 캐시가 아님 |
| 초안 모델 · drafter | 검증할 후보 토큰을 제안하는 모델. 사용자의 최종 답변을 단독으로 결정하지 않음 |
| MTP / DFlash2 | 이 사례에서 대조한 내장 다중 토큰 예측과 외부 초안 방식 |
| MoE · mixture of experts | 토큰마다 일부 전문가를 선택하는 구조. 활성 수와 전체 수를 구분 |
| 원문 유지 · original-response fallback | 일반 교정 실패 시 새 오류 문구 대신 생성된 원본을 전달 |
| 미로드 · unloaded | 설치 또는 지정된 모델이지만 관측한 시점에 실행 인스턴스가 없음 |

[측정 예시](04-measure-baseline.md)를 보거나, 빈칸이 무엇을 뜻하는지 [데이터 사전](data-dictionary.md)에서 찾아보세요.

---

[English](../en/glossary.md) · [목차](../../README.ko.md) · [이전](09-reproduce-and-troubleshoot.md) · [다음](data-dictionary.md)
