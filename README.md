# apick-video-subtitle-export

영상의 자막을 내려받아 텍스트 파일로 저장합니다. 회의록·요약·번역 전처리에 씁니다.

[![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) ![python](https://img.shields.io/badge/python-3.9%2B-3776ab) [![APICK](https://img.shields.io/badge/API-apick.app-0a7cff)](https://apick.app)

문서 발급·변환 시스템 · [에이픽(APICK)](https://apick.app) REST API 를 API 키로 호출하는 Python 명령줄 도구입니다.

## 하는 일

- 자막 언어 지정
- 텍스트(.txt) 저장
- 자막 길이 확인

## 설치

```bash
git clone https://github.com/lead788/apick-video-subtitle-export.git
cd apick-video-subtitle-export
cp .env.example .env   # APICK_API_KEY 를 채웁니다
python video-subtitle-export.py --help
```

Python 3.9 이상이면 됩니다. 표준 라이브러리만 사용하므로 `pip install` 이 필요 없습니다.

API 키는 [apick.app](https://apick.app) 가입 후 마이페이지에서 발급합니다. 키는 환경변수 `APICK_API_KEY`(또는 현재 폴더의 `.env`)로만 받으며, 명령줄 인자로는 받지 않습니다.

## 사용법

```bash
python video-subtitle-export.py examples/sample.txt --out result.csv
```

**입력** — 한 줄에 값 하나인 텍스트 파일(`#` 으로 시작하는 줄은 주석) 또는 값을 직접 넘깁니다.

**옵션**

| 옵션 | 설명 | 기본값 |
| --- | --- | --- |
| `--lang` | 자막 언어 코드 | `ko` |
| `--out <파일>` | 결과 저장. 확장자(csv·json·md·html)로 형식 결정 | 표준 출력 |
| `--format <형식>` | csv · json · md · html | `md` |
| `--dry-run` | 호출하지 않고 요청 계획만 출력 | - |
| `--yes` | 10회 초과 호출 확인 | - |
| `--limit <N>` | 앞의 N건만 처리 | 전체 |
| `--delay <ms>` | 호출 사이 대기 | `0` |

## 결과 예시

아래는 모의 응답으로 만든 예시입니다(값은 가상입니다).

| 입력값 | 자막 글자 수 | 언어 | 저장 파일 | 처리상태 |
| --- | --- | --- | --- | --- |
| https://www.youtube.com/watch?v=abc | 13 | ko | out\video-subtitle-export_https_www.youtube.com_watch_v_abc.txt | 완료 |

결과 열: `입력값`, `자막 글자 수`, `언어`, `저장 파일`, `처리상태`

## 호출하는 API

`POST /rest/youtube_subtitle`

호출마다 에이픽 포인트가 차감될 수 있습니다. 실제 사용량은 응답의 사용 포인트(요약 줄에 표시)로 확인하세요. 10회를 넘는 호출은 `--yes` 없이는 실행되지 않으므로, 먼저 `--dry-run` 으로 호출 횟수를 확인하세요. 요청 제한(429)·일시 점검(503) 응답만 자동으로 다시 시도하며, 그 외 실패는 다시 시도하지 않습니다(중복 과금 방지).

## 테스트

```bash
python -m unittest discover -s tests
```

시험은 모의 응답만 사용하므로 API 키·네트워크·포인트가 필요 없습니다.

## 상표 안내

구글·유튜브·링크드인·네이버 등 언급된 이름은 각 권리자의 상표이며, 이 프로젝트는 해당 회사와 제휴·후원·보증 관계가 없습니다. 에이픽 API 로 조회한 결과를 정리하는 도구일 뿐입니다.

## 보안

- API 키를 코드·명령줄·로그에 남기지 마세요. `.env` 는 `.gitignore` 에 포함되어 있습니다.
- CSV 로 저장할 때 `=`, `+`, `-`, `@` 로 시작하는 값은 스프레드시트 수식 주입을 막기 위해 앞에 작은따옴표를 붙입니다.
- 개인정보가 담긴 입력·결과 파일은 보관 기간과 접근 권한을 직접 관리하세요.

## 문의

[apick.app](https://apick.app) 또는 helloworld@codeline.kr

## 라이선스

[MIT](LICENSE)
