[English](../en/02-configure-hermes.md) · [목차](../../README.ko.md) · [이전](01-install-stack.md) · [다음](03-profiles-and-models.md)

# 02 · Hermes Agent 설치와 기본 구성

LM Studio [직접 호출](01-install-stack.md)에 성공하면 **같은 모델에 Hermes를 통해 요청**합니다. 두 경로의 결과를 비교하면 모델 자체의 문제와 연동 문제를 구분할 수 있습니다. 봇이나 추가 모델은 필요하지 않습니다.

## 1. 설치 및 터미널 확인

[공식 설치 안내](https://hermesagent.com/docs/getting-started/installation)에서 Mac용 앱 또는 명령줄 설치를 선택합니다.[1] 터미널에서만 사용할 경우 **Without Hermes Desktop** 절을 따릅니다. 설치 스크립트는 출처와 내용을 확인한 뒤 실행합니다. 이미 설치한 경우에는 재설치하지 않고 새 터미널에서 다음 항목을 확인합니다.

```sh
hermes --version
hermes doctor
hermes profile list
hermes profile create --help
```

이 가이드는 Hermes Agent v1.0.3 명령을 기준으로 합니다. `hermes`를 찾지 못하면 터미널을 다시 열고 설치 경로를 확인합니다. 진단 중 특정 클라우드 서비스의 키가 없다는 안내가 표시되면 해당 서비스가 이번 구성에 필요한지 먼저 확인합니다.

## 2. 연습용 프로필 생성

`labchat`은 예시 이름입니다. 같은 이름이 이미 있으면 새 이름으로 바꿔 이후 명령에도 동일하게 적용합니다. 프로필마다 설정과 세션을 별도로 관리할 수 있습니다.[2]

```sh
hermes profile create labchat --no-credentials --no-alias
hermes -p labchat config path
hermes -p labchat model
```

- `--no-credentials`는 시작 프로필의 키·로그인 정보·모델을 복사하지 않도록 설정합니다. `--no-alias`는 별도 실행 명령을 만들지 않습니다. 두 옵션만으로 다른 제공자의 공유 로그인까지 차단할 수는 없습니다.
- 모델 선택 화면에서 **LM Studio**를 선택합니다. 서버 주소 예시는 `http://127.0.0.1:1234/v1`입니다. 주소 끝에 채팅 경로를 붙이지 않습니다. 답변 모델은 앞 장에서 확인한 **로드된 ID**로 지정합니다.
- 인증이 필요한 경우에는 해당 프로필의 보안 입력 화면이나 설정 폴더의 `.env`에 `LM_API_KEY`를 설정합니다. `config.yaml`에는 키 값 대신 참조만 기록합니다.[3] 키는 대화나 Git에 올리지 않습니다.

## 3. 동일한 요청으로 연결 검증

```sh
hermes -p labchat chat --oneshot -q 'Reply with the single word READY.'
```

`READY`가 표시되면 첫 응답을 받은 것입니다. 응답 문구만으로는 모델을 식별할 수 없으므로 LM Studio에서 해당 요청의 **모델 ID와 종료 상태**를 확인합니다. 민감한 자료를 다루기 전에 보조 모델과 대체 경로, 도구 권한을 점검합니다. 모델 선택이 잘못된 경우에는 같은 프로필에서 이전 모델로 복원합니다.

## 선택 사항: Telegram 연결

CLI만 사용한다면 이 단계를 생략합니다. Telegram을 사용하려면 전용 봇을 만들고 설정 마법사에서 토큰과 허용 사용자를 지정합니다.[4] 메시지는 기기 밖으로 전송되므로 민감하지 않은 문장으로 시험합니다.

```sh
hermes -p labchat gateway setup
hermes -p labchat gateway status
```

두 번째 명령은 상태만 조회합니다. 실행 중인 게이트웨이가 없다면 전용 시험 환경에서 `hermes -p labchat gateway run`으로 전경 실행할 수 있습니다. 같은 봇을 담당하는 게이트웨이를 중복 실행하지 않습니다. 되돌릴 때는 실습에서 추가한 연결만 해제합니다.

## Sources

[1] https://hermesagent.com/docs/getting-started/installation

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[4] https://hermesagent.com/docs/user-guide/messaging/telegram

---

[English](../en/02-configure-hermes.md) · [목차](../../README.ko.md) · [이전](01-install-stack.md) · [다음](03-profiles-and-models.md)
