[English](../en/sources.md) · [목차](../../README.ko.md) · [이전](data-dictionary.md)

# 출처와 검증 범위

설치 화면이 가이드와 조금 다른가요? 제품 설정은 아래 공식 안내를, 이 Mac에서 측정한 수치는 실험 자료를 참고하세요. 어느 쪽에서 가져온 정보인지 구분해 뒀어요.

## 자료의 성격

- **Hermes**: 설치[1], 프로필[2], 설정[3].
- **메시징**: 선택적 Telegram 연동[4].
- **LM Studio**: CLI[5], 로컬 서버[6], 채팅[7].
- **API와 앱**: 판단[8], 모델 목록[9], 다운로드[10].
- **접근 제어**: 인증[11], 루프백 바인딩[12].
- **모델 카드**: 답변 가중치[13], 초안 모델[14], 판단 모델[15]. 내려받기 전에 사용 조건을 확인하세요. 다른 장비의 모델 카드 수치는 이 장비의 실측값으로 쓰지 않았어요. 가중치나 공급자 코드는 배포하지 않아요.
- **직접 관측**: 2026-12-21 기준 Mac Studio 한 대에서 얻은 사례예요. [합성 실험](../../data/runs.csv), [검산 결과](../../data/summary.json), [처리 경로](../../assets/ko/local-stack.svg)를 함께 보세요. 실제 프로필명과 로그는 뺐어요. 이전 Swift 실험과 교정 검증은 요약만 실었어요.

## 어디까지 확인했나요?

상태 조회 명령, 설치된 CLI 도움말, 공식 문서와 기존 시험 결과를 대조했어요. 새 Mac에 재설치하거나 독자의 봇으로 메시지를 보내지는 않았어요. 가중치 리비전과 모든 시작 옵션을 고정한 재실험도 아니에요. 여기서 제공하는 오프라인 명령은 기록된 집계를 검사해요. 외부 클라우드와 메시징 서비스의 조건이나 비용은 별도로 확인해 주세요.

아래 링크는 2026-12-21에 확인했어요. 명령이 다르게 보이면 사용 중인 버전의 도움말과 비교해 보세요.

## Sources

[1] https://hermesagent.com/docs/getting-started/installation

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[4] https://hermesagent.com/docs/user-guide/messaging/telegram

[5] https://lmstudio.ai/docs/cli

[6] https://lmstudio.ai/docs/developer/core/server

[7] https://lmstudio.ai/docs/developer/openai-compat/chat-completions

[8] https://lmstudio.ai/docs/developer/jev-compat/systemone

[9] https://lmstudio.ai/docs/developer/rest/list

[10] https://lmstudio.ai/download

[11] https://lmstudio.ai/docs/developer/core/authentication

[12] https://lmstudio.ai/docs/cli/serve/server-start

[13] https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

[14] https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

[15] https://huggingface.co/ggml-org/Kev-4B-GGUF

---

[English](../en/sources.md) · [목차](../../README.ko.md) · [이전](data-dictionary.md)
