[English](../en/data-dictionary.md) · [목차](../../README.ko.md) · [이전](glossary.md) · [다음](sources.md)

# 측정 데이터 사전

[runs.csv](../../data/runs.csv)는 합성 실험 71행을 담고 있습니다. `suite + case_id + condition` 조합으로 행을 식별합니다. 실제 대화, 요청 시각, 세션 식별자, 생성된 답변 원문은 포함하지 않습니다.

- `decode`: 내장 `mtp`와 외부 `dflash`를 비교한 16쌍, 32행입니다. MTP의 캐시 복원량은 미확인이라 빈칸으로 표시했습니다. 준비 호출과 한쪽에서만 수행한 진단은 제외했습니다.
- `control`: 이전 DFlash2 설정에서 캐시 복원 없이 측정한 `fresh` 8행입니다. `ram`의 단문·긴 입력 최초 요청과 대조합니다. 이름이 같은 `decode` 문항과는 입력 앞의 실험 번호가 다릅니다.
- `ram`: 준비 요청을 제외한 31행입니다. `first`는 최초 사용, `again`은 동일 입력 반복, `changed`는 마지막 요청만 변경한 경우입니다. `follow`는 응답 시간만 측정했습니다.

| 열 | 뜻 |
|---|---|
| `suite` | 실험 묶음 |
| `case_id` | 합성 문항 키. `suite`와 `condition`을 함께 사용 |
| `condition` | 가속 방식 또는 입력 재사용 단계 |
| `api` | `native` 네이티브 스트림, `compat` 호환 스트림, `quality` 비스트리밍 호환 |
| `temperature` | 요청 온도 |
| `input_tokens` | 템플릿 적용 후 입력 수 |
| `cached_tokens` | 복원 수. 빈칸은 미확인, 0은 복원 없음 |
| `output_tokens` | 추론을 포함한 출력 수 |
| `cap` | 출력 예산, 토큰 단위 |
| `finish` | `length` 상한, `stop` 정상 종료, `tool_calls` 실행하지 않은 호출 제안 |
| `first_s` | 첫 내용 이벤트까지 초. 비스트리밍은 공란 |
| `visible_s` | 첫 가시 본문까지 초. 없거나 비스트리밍이면 공란 |
| `wall_s` | 로컬 API 완료까지 초 |
| `engine_tps` | 워커가 보고한 생성 속도, tok/s |
| `native_tps` | 네이티브 API 속도, tok/s. 그 외 공란 |
| `quality_ok` | 규칙 검사 1은 통과. 미채점은 공란 |

`native`는 `/api/v1/chat`으로, 나머지는 `/v1/chat/completions`로 요청했습니다. [문항](../../data/cases.json)에서 `neg`는 문자열, `call`은 도구 인자, `long`은 검색한 코드를 확인합니다. 이 세 문항은 일반적인 언어 능력을 평가하지 않습니다.

**재현 범위:** 문항 템플릿은 지시문 형태로 편집한 예시입니다. 기존 측정값은 그대로 유지했으며, 편집한 문구로 새로 실행한 결과가 아닙니다. 과거 입력 문구는 이전 리비전 `20ff687`에 있습니다.

[교정 관측값](../../data/editing.json)은 별도 시험입니다. `local_s`는 로컬 교정 성공 시간, `delays_s`는 격리한 지연 조건별 처리 시간이며 단위는 초입니다. `budget_s`는 공유 대기 한도, `retained`는 전송·저장 원문이 일치한 건수입니다. 두 실험은 합산하지 않습니다. 과거 MoE 사례는 별도 기록입니다.

---

[English](../en/data-dictionary.md) · [목차](../../README.ko.md) · [이전](glossary.md) · [다음](sources.md)
