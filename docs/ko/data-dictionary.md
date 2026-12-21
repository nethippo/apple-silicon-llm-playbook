[English](../en/data-dictionary.md) · [목차](../../README.ko.md) · [이전](glossary.md) · [다음](sources.md)

# 측정 데이터 사전

[runs.csv](../../data/runs.csv)를 열면 합성 실험 71행이 보여요. 같은 문항이 여러 번 나와도 `suite + case_id + condition` 조합으로 한 행을 찾을 수 있어요. 실제 대화, 요청 시각, 세션 식별자, 생성한 답변 원문은 담지 않았어요.

- `decode`: 내장 `mtp`와 외부 `dflash`를 비교한 16쌍, 32행이에요. MTP의 캐시 복원량은 알 수 없어 비워 뒀어요. 준비 호출과 한쪽에서만 수행한 진단은 제외했어요.
- `control`: 이전 DFlash2 설정에서 캐시 복원 없이 측정한 `fresh` 8행이에요. `ram`의 단문·긴 입력 첫 요청과 비교하세요. 이름이 같은 `decode` 문항은 입력 앞의 실험 번호가 달라요.
- `ram`: 준비 요청을 뺀 31행이에요. `first`는 첫 사용, `again`은 완전 반복, `changed`는 마지막 질문만 바꾼 경우예요. `follow`는 응답 시간만 측정했어요.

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

`native`는 `/api/v1/chat`으로, 나머지는 `/v1/chat/completions`로 보냈어요. [문항](../../data/cases.json)에서 입력을 만드는 규칙을 살펴보세요. `neg`는 문자열 검사, `call`은 도구 인자 확인, `long`은 코드 검색이에요. 이 세 문항으로 언어 능력 전반을 평가할 수는 없어요. 한국어 교정 지연과 과거 MoE 사례는 별도 시험이라 이 CSV에는 없어요.

---

[English](../en/data-dictionary.md) · [목차](../../README.ko.md) · [이전](glossary.md) · [다음](sources.md)
