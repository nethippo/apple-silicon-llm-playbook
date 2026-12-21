[English](../en/08-agent-routing.md) · [목차](../../README.ko.md) · [이전](07-korean-optimization.md) · [다음](09-reproduce-and-troubleshoot.md)

# 08 · 에이전트 판단과 응답 전달 최적화

**‘peach를 대문자로 바꿔 줘’라는 요청에도 깊은 추론이 필요할까요?** 짧은 작업이라면 판단 모델을 먼저 부르는 시간이 오히려 더 길 수도 있어요. 그래서 이 단계는 선택 사항이에요.

이 구성에서는 `kev-4b`가 llama.cpp에서 판단을 맡아요.[15] LM Studio의 `POST /v1/systemone`에 넣을 값은 대화 모델이 아니라 실행 중인 판단 모델의 식별자예요.[8]

## 누가 결정하고 누가 답할까요?

1. Hermes가 이번 질문에 선택한 답변 모델과 수동 옵션부터 확인하세요. 프로필의 기본값보다 세션 설정이나 이번 요청의 선택이 우선할 수 있어요.
2. 직접 만든 확장 `jev-router`는 일부 요청에서만 의도나 추론 필요성을 물어봐요. 아래는 그 원리를 설명하기 위한 합성 예시예요. 키나 실제 대화 기록은 넣지 마세요.

```json
{
  "model": "kev-4b",
  "state": "대문자로 바꿔줘: peach",
  "questions": {
    "route": {
      "type": "choice",
      "instructions": "Decide whether a literal rewrite is sufficient.",
      "criteria": {"literal": "Verbatim transformation only", "other": "Requires judgment or calculation"}
    }
  }
}
```

3. 응답 모델 ID와 `answers.route.choice`를 확인하세요. 분류 결과는 조언일 뿐 도구 실행 허가가 아니에요. 판단에 실패하거나 질문이 모호하다면 기존 설정을 유지해요. 수동 설정과 도구의 후속 응답도 건드리지 않아요.
4. 추론 끄기가 실제로 지원되고 요청에도 적용됐는지 확인하세요. 이번 oMLX 구성에서는 확인할 수 없어 설정을 그대로 뒀어요. 답변 모델을 분류 모델로 바꾸지는 않아요.

## 기다리는 시간을 나눠 보세요

`대문자로 바꿔줘: peach`와 `25에 17을 더하면?`를 각각 시도해 보세요. 질문마다 분류 시작과 종료, 주 요청 전송과 완료, 교정 종료, 최종 전송 시각을 기록하세요. 분류 자체가 실패해 호출을 건너뛴 건 성능 개선으로 세지 마세요. 도구 호출은 제안된 이름과 인자만 검사해도 돼요.

![로컬과 클라우드의 서로 다른 응답 경로](../../assets/ko/local-stack.svg)

실선을 따라가면 답변이 만들어지는 경로를, 점선을 따라가면 조건부 조언을 볼 수 있어요. 데이터를 이 Mac에만 두고 싶다면 클라우드 분담과 외부 메신저를 사용하지 마세요. 판단 단계를 더한 뒤 오히려 느려졌다면 그 단계만 빼고 같은 질문에 걸리는 시간을 비교해 보세요.

## Sources

[8] https://lmstudio.ai/docs/developer/jev-compat/systemone

[15] https://huggingface.co/ggml-org/Kev-4B-GGUF

---

[English](../en/08-agent-routing.md) · [목차](../../README.ko.md) · [이전](07-korean-optimization.md) · [다음](09-reproduce-and-troubleshoot.md)
