[English](../en/08-agent-routing.md) · [목차](../../README.ko.md) · [이전](07-korean-optimization.md) · [다음](09-reproduce-and-troubleshoot.md)

# 08 · 에이전트 판단과 응답 전달 최적화

**단순한 대문자 변환은 판단 모델을 호출하는 시간보다 직접 처리하는 시간이 짧을 수 있습니다.** 별도의 판단 단계는 선택 사항이며, 분류에 걸린 시간을 포함해 효과를 평가합니다.

이 구성에서는 `kev-4b`가 llama.cpp에서 판단을 담당합니다.[15] LM Studio의 `POST /v1/systemone`에는 대화 모델이 아니라 실행 중인 판단 모델의 식별자를 지정합니다.[8]

## 판단 모델과 답변 모델의 역할

1. Hermes가 이번 요청에 선택한 답변 모델과 수동 옵션을 확인합니다. 프로필의 기본값보다 세션 설정이나 이번 요청의 선택이 우선할 수 있습니다.
2. 별도로 개발한 `jev-router`는 일부 요청에서만 의도나 추론 필요성을 분류합니다. 다음은 실제 대화나 인증정보를 포함하지 않은 합성 예시입니다.

```json
{
  "model": "kev-4b",
  "state": "peach를 대문자로 변환합니다.",
  "questions": {
    "route": {
      "type": "choice",
      "instructions": "Decide whether a literal rewrite is sufficient.",
      "criteria": {"literal": "Verbatim transformation only", "other": "Requires judgment or calculation"}
    }
  }
}
```

3. 응답 모델 ID와 `answers.route.choice`를 확인합니다. 분류 결과는 참고 정보이며 도구 실행 권한을 부여하지 않습니다. 판단에 실패하거나 요청이 모호하면 기존 설정을 유지합니다. 수동 설정과 도구의 후속 응답도 변경하지 않습니다.
4. 모델이 추론 끄기를 지원하고 해당 옵션이 실제 요청에 적용됐는지 확인합니다. 이 사례의 oMLX 구성에서는 지원 여부를 확증하지 못해 설정을 유지했습니다. 판단 모델은 답변 모델을 대체하지 않습니다.

## 단계별 지연 측정

`peach를 대문자로 변환합니다.`와 `25와 17의 합을 계산합니다.`를 대조합니다. 요청마다 분류 시작과 종료, 주 요청 전송과 완료, 교정 종료, 최종 전송 시각을 기록합니다. 분류 실패로 호출을 건너뛴 경우를 성능 개선으로 집계하지 않습니다. 도구 호출은 실행하지 않고 제안된 이름과 인자만 확인합니다.

![로컬과 클라우드의 서로 다른 응답 경로](../../assets/ko/local-stack.svg)

실선은 답변 생성 경로, 점선은 조건부 판단을 표시합니다. 데이터를 Mac 안에서만 처리하려면 클라우드 분담과 외부 메신저를 사용하지 않습니다. 판단 단계를 추가한 뒤 지연이 증가하면 해당 단계만 제외하고 동일한 요청을 다시 측정합니다.

## Sources

[8] https://lmstudio.ai/docs/developer/jev-compat/systemone

[15] https://huggingface.co/ggml-org/Kev-4B-GGUF

---

[English](../en/08-agent-routing.md) · [목차](../../README.ko.md) · [이전](07-korean-optimization.md) · [다음](09-reproduce-and-troubleshoot.md)
