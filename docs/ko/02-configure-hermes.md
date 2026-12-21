[English](../en/02-configure-hermes.md) · [목차](../../README.ko.md) · [이전](01-install-stack.md) · [다음](03-profiles-and-models.md)

# 02 · Hermes Agent 설치와 기본 구성

LM Studio에서 짧은 답을 받으셨나요? 이제 **같은 모델에 Hermes를 통해 질문**해 볼게요. 아직은 봇도, 두 번째 모델도 필요 없어요. 먼저 [직접 호출](01-install-stack.md)이 되는지 확인해 주세요. 이 순서로 하면 문제가 생겨도 어디부터 살펴볼지 훨씬 분명해져요.

## 1. 설치한 다음 터미널에서 확인해요

[공식 설치 안내](https://hermesagent.com/docs/getting-started/installation)에서 Mac용 앱 또는 명령줄 설치 중 하나를 선택하세요.[1] 터미널 위주라면 안내의 **Without Hermes Desktop** 절을 따라가세요. 설치 스크립트는 출처와 내용을 확인한 뒤 실행하고, 이미 설치돼 있다면 덮어쓸 필요가 없어요. 새 터미널에서 다음을 확인하세요.

```sh
hermes --version
hermes doctor
hermes profile list
hermes profile create --help
```

여기서는 Hermes Agent v1.0.3의 명령을 기준으로 설명해요. `hermes`를 찾지 못하면 터미널을 다시 열고 설치 안내의 경로 설정을 확인하세요. 진단에 다른 클라우드 서비스의 키가 없다고 나오더라도 그 서비스가 이번 실습에 필요한지 먼저 살펴보세요.

## 2. 연습용 프로필을 따로 만들어요

`labchat`은 이 가이드에서 만든 예시 이름이에요. 목록에 이미 있다면 첫 명령을 건너뛰고 새 이름을 정해 이후 명령에도 같은 이름을 써 주세요. 프로필은 설정과 세션을 나누는 단위예요.[2]

```sh
hermes profile create labchat --no-credentials --no-alias
hermes -p labchat config path
hermes -p labchat model
```

- `--no-credentials`는 시작 프로필의 키·로그인·모델을 복사하지 않게 해요. `--no-alias`는 별도 실행 명령을 만들지 않아요. 이 옵션들이 다른 제공자의 공유 로그인까지 차단하는 보안 경계는 아니에요.
- 선택 화면에서 **LM Studio**를 고르세요. 서버 주소 예시는 `http://127.0.0.1:1234/v1`이에요. 끝에 채팅 경로를 붙이지 마세요. 답변 모델에는 앞 장에서 확인한 **로드된 ID**를 사용하세요.
- 인증이 필요하면 이 프로필의 비밀값 입력 경로나 해당 설정 폴더의 `.env`에 `LM_API_KEY`를 설정하세요. `config.yaml`에는 값 대신 참조만 남길 수 있어요.[3] 키는 대화나 Git에 올리지 마세요.

## 3. 같은 질문을 건네 보세요

```sh
hermes -p labchat chat --oneshot -q 'Reply with the single word READY.'
```

`READY`가 보이면 첫 대화가 된 거예요. 다만 이 한 단어로 어떤 모델이 답했는지 알 수는 없어요. LM Studio의 해당 요청에서 **모델 ID와 종료 상태**를 확인하세요. 원치 않는 외부 전송을 피하려면 보조 모델과 대체 경로, 도구 권한도 먼저 검토하세요. 모델 선택이 틀렸다면 같은 프로필의 선택 화면에서 이전 값으로 돌리면 돼요.

## 선택 사항: Telegram 연결

CLI가 잘 된다면 여기서 멈춰도 좋아요. Telegram을 쓰려면 전용 봇을 만들고, 설정 마법사에서 토큰과 허용 사용자를 지정하세요.[4] 메시지는 기기 밖으로 나가므로 첫 시험은 민감하지 않은 문장으로 하세요.

```sh
hermes -p labchat gateway setup
hermes -p labchat gateway status
```

두 번째 명령은 상태만 확인해요. 게이트웨이가 없다면 전용 시험 환경에서 `hermes -p labchat gateway run`으로 전경 실행할 수 있어요. 이미 같은 봇을 담당하는 게이트웨이가 있다면 중복으로 띄우지 마세요. 원복할 때는 방금 추가한 연결만 해제하세요.

## Sources

[1] https://hermesagent.com/docs/getting-started/installation

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[4] https://hermesagent.com/docs/user-guide/messaging/telegram

---

[English](../en/02-configure-hermes.md) · [목차](../../README.ko.md) · [이전](01-install-stack.md) · [다음](03-profiles-and-models.md)
