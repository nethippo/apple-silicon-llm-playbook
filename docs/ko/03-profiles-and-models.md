[English](../en/03-profiles-and-models.md) · [목차](../../README.ko.md) · [이전](02-configure-hermes.md) · [다음](04-measure-baseline.md)

# 03 · 프로필별 LLM 연결과 검증

**두 프로필에서 모델 인스턴스 하나를 공유할 수 있습니다.** 글쓰기와 업무용 대화의 설정과 기록만 구분할 때는 같은 모델을 두 번 로드할 필요가 없습니다. 서로 다른 모델이나 서버가 필요한 경우에만 연결을 분리합니다.

## 한 모델을 두 프로필에서 쓰기

[앞 장](02-configure-hermes.md)에서 만든 `labchat`을 유지하고 `labwork`이라는 예시 프로필을 추가합니다. 같은 이름이 이미 있으면 사용하지 않는 이름을 지정합니다. 각 프로필의 지침과 세션은 별도로 관리합니다.[2]

```sh
hermes profile list
lms ps --json
hermes profile create labwork --no-credentials --no-alias
hermes -p labwork config path
hermes -p labwork model
```

1. 프로필마다 설정 경로가 다른지 확인합니다. 기존 설정은 안전한 곳에 백업합니다. 각 폴더의 `SOUL.md`에는 역할을, `config.yaml`에는 모델 연결 정보를 기록합니다.[3]
2. 두 프로필에서 동일한 LM Studio 서버와 채팅 모델을 선택합니다. [공유 연결 예시](../../examples/shared-local.example.yaml)의 `model` 블록에서 `provider`는 `lmstudio`, `base_url`은 서버의 `/v1`까지, `default`는 실행 중인 모델의 ID로 설정합니다. 자리표시자만 실제 값으로 교체하고 설정 파일 전체를 덮어쓰지 않습니다.
3. `${LM_API_KEY}`는 인증 키 자체가 아니라 키를 가리키는 참조입니다. 각 프로필이 사용할 수 있는 키를 별도로 확인하며 다른 프로필의 파일을 복사하지 않습니다. 역할에 따른 차이는 한쪽 프로필에만 “별도 요청이 없으면 한 문장으로 답합니다”라는 지침을 추가해 확인합니다.

```sh
hermes -p labchat chat --oneshot -q 'Reply with the single word READY.'
hermes -p labwork chat --oneshot -q 'Reply with the single word READY.'
lms ps --json
```

**검증 기준:** 두 요청이 같은 응답 모델 ID로 전달되고 추가 인스턴스가 생기지 않았는지 확인합니다.[9] 양쪽에서 `READY`를 받았다는 사실만으로는 세션 격리를 입증할 수 없습니다. 한쪽 대화에만 가상의 표식을 넣고 상대 프로필의 새 세션 기록에 표식이 없는지 확인합니다. 프로필 분리는 운영체제 사용자 격리와 다릅니다.

## 별도 모델 연결

같은 서버에 두 모델이 이미 로드된 경우에는 주소를 유지하고 대상 ID만 변경합니다. 별도 서버를 사용하는 경우에는 [두 번째 서버 예시](../../examples/separate-local.example.yaml)를 참고합니다. 다음은 **선택 실습**입니다.

```sh
hermes profile create labalt --no-credentials --no-alias
hermes -p labalt config path
hermes -p labalt model
```

`custom` 제공자와 `http://127.0.0.1:1235/v1`은 예시입니다. 위 명령은 새 서버를 시작하지 않습니다. 두 번째 서버를 준비한 경우에만 [직접 호출](01-install-stack.md) 예제의 포트도 변경하고 로드 목록과 응답 ID를 확인합니다. `${LAB_SECOND_API_KEY}`는 해당 서버에만 사용합니다.

## 연결 오류 진단

- 응답 모델이 예상과 다르면 새 대화에서 확인한 뒤 `/model`로 지정한 세션별 설정을 점검합니다. 마지막으로 로드한 모델이 자동 선택된다고 가정하지 않습니다.
- 401 오류가 발생하면 선택한 프로필의 인증 참조와 서버를 확인합니다. 대상 모델이 로드되지 않았다면 요청을 중단하고 메모리 여유부터 점검합니다.
- 로컬 전용 환경에서는 클라우드로 자동 전환하지 않습니다. 클라우드를 추가할 경우 전송할 수 있는 데이터와 비용 한도를 정하고 별도 프로필에서 합성 문장으로 검증합니다. 복구할 때는 시험용 프로필의 백업만 복원합니다.

## Sources

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[9] https://lmstudio.ai/docs/developer/rest/list

---

[English](../en/03-profiles-and-models.md) · [목차](../../README.ko.md) · [이전](02-configure-hermes.md) · [다음](04-measure-baseline.md)
