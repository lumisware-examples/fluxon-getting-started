# 기능별 워크 모듈 입문 예제 15개

개발 저장소의 `backend/temp/work_lib.pyi`(공개 배포본의 `temp/work_lib.pyi`)에 정의된 API를 작은 단위로 익히는 기본 예제 15개와 DB 준비 모듈 1개입니다. **1–6번과 12번은 DB 없이 실행**하고, 7–11번은 `ExampleMysqlSetup`으로 준비한 MySQL 실습 테이블을 사용합니다. 기존 `demo_service`의 상품 관리와 독립된 서비스입니다.

예제마다 Python 원본, KOR·USA 메시지, 기본 요청 JSON을 제공합니다. 실패·영어 요청은 [test/cases](test/cases)에 있습니다. 자동화 검증은 [backend/tests/test_examples.py](../../tests/test_examples.py)입니다.

## 준비와 폴더 구조

```text
example_service/              # Gateway service = example_service
├── src/                      # 기본 예제 15개 + DB 준비 모듈 1개
├── sql/                      # 모듈이 불러오는 번호별 SQL
├── msg/                      # ret_code별 KOR·USA 문구
├── test/                     # 요청 JSON: 기본 요청과 cases의 추가 요청
├── svc_info/                 # 비밀값 없는 공개 실습 설정
├── svc_common/               # 이 서비스의 공통 함수
└── exec/                     # 빌드·배포 결과가 들어갈 위치
```

- Gateway와 Fluxon 워커가 실행 중이어야 합니다. Python 파일은 `work_lib.FLXWork` 기반이므로 독립 Python 웹 서버로 실행하지 않습니다.
- 요청 위치는 `com_code=fluxondemo`, `group=demo_group`, **`service=example_service`**입니다. `call`은 아래 클래스 이름입니다.
- 소스는 워커의 `/app/modules/fluxondemo/demo_group/example_service`에 반영합니다. 실제 호스트 경로와 컨테이너 이름은 자신의 설치 설정을 확인하세요.
- `src` 변경만으로 기존 실행 파일이 갱신되지는 않습니다. 아래 빌드·배포 절차를 따릅니다. `exec`에 원본을 복사해 배포를 대신하지 않습니다.
- 프런트엔드 상단 **워크 모듈 예제** 메뉴(`/examples`)에서 15개 기본 예제와 준비 모듈을 실행할 수 있습니다. 이 페이지는 `demo_group/example_service`를 호출하며 상품 화면의 대상은 유지합니다. 메시지 송수신은 이 페이지의 ExampleEcho로 실습합니다. [프런트엔드 안내](../../../frontend/README.md)를 참고하세요.

## 화면으로 실행하기

1. 프런트엔드를 실행하고 [워크 모듈 예제](http://localhost:5173/examples)를 엽니다.
2. MySQL 예제 전에는 **ExampleMysqlSetup 실행**으로 테이블을 준비합니다. 페이지 접속으로 자동 생성하지 않습니다.
3. 예제와 준비된 입력을 선택하고 request_data JSON을 수정합니다.
4. **선택한 예제 실행**을 누르고 마지막 송신·수신 JSON과 스낵바를 확인합니다.

기본 입력·실패 입력 버튼은 값만 불러옵니다. KOR·USA 선택으로 메시지 언어를 비교할 수 있으며, 각 예제의 입력·마지막 결과는 페이지 안에서 전환해도 유지됩니다. 암호화 설정과 결과 폴링은 기존 공통 전송을 사용합니다. 아래 curl 방식으로도 같은 요청을 실행할 수 있습니다.

## 예제 목록과 학습 순서

| 순서 | 코드 | 배울 API·개념 | DB |
| --- | --- | --- | --- |
| MySQL 준비 | [ExampleMysqlSetup](src/ExampleMysqlSetup.py) | 실습 테이블 생성, 반복 실행 시 데이터 유지 | MySQL |
| 1 | [ExampleEcho](src/ExampleEcho.py) | `FLX_Get_Request_Data`, `FLX_Return_Normal` | 없음 |
| 2 | [ExampleValidation](src/ExampleValidation.py) | `FLX_Check_Request_Data`, 필수 키와 업무 값 검사 | 없음 |
| 3 | [ExampleTypeConversion](src/ExampleTypeConversion.py) | `FLX_Check_Request_Data`, `FLX_Type_Convert` | 없음 |
| 4 | [ExampleResponse](src/ExampleResponse.py) | `FLX_Return_Normal`, `FLX_Return_Error`, 메시지 치환 | 없음 |
| 5 | [ExampleConfig](src/ExampleConfig.py) | `FLX_Get_Info_Read`, `FLX_Get_Info_Values` | 없음 |
| 6 | [ExampleCommon](src/ExampleCommon.py) | `FLX_Call_Common_Func`, `FLX_Get_Common_Obj` | 없음 |
| 7 | [ExampleMySqlSelect](src/ExampleMySqlSelect.py) | 목록·단건·스칼라 SELECT, SQL 바인딩 | MySQL |
| 8 | [ExampleMySqlInsert](src/ExampleMySqlInsert.py) | INSERT, AUTO_INCREMENT, `last_id` | MySQL |
| 9 | [ExampleMySqlUpdate](src/ExampleMySqlUpdate.py) | `FOR UPDATE`, UPDATE, 대상 없음 | MySQL |
| 10 | [ExampleMySqlDelete](src/ExampleMySqlDelete.py) | 다른 모듈 SQL 재사용, DELETE | MySQL |
| 11 | [ExampleTransaction](src/ExampleTransaction.py) | INSERT 2개의 commit/rollback | MySQL |
| 12 | [ExampleDelayedResult](src/ExampleDelayedResult.py) | `FLX_Get_UUID`, 로그, Gateway 결과 폴링 | 없음 |
| 13 | [ExamplePassword](src/ExamplePassword.py) | 비밀번호 해시 생성·검증 | 없음 |
| 14 | [ExampleAuthToken](src/ExampleAuthToken.py) | 인증 토큰 발급·조회·갱신 | 없음 |
| 15 | [ExampleBusinessToken](src/ExampleBusinessToken.py) | 업무용 토큰 발급·조회·갱신 | 없음 |
| 16 | [ExampleBatch](src/ExampleBatch.py) | `case="batch"`, `FLX_Check_Stop`으로 취소·종료 확인 | 없음 |
| 17 | [ExampleScheduleSet](src/ExampleScheduleSet.py) | `FLX_Scheduler_Rule`, `FLX_Scheduler_Registry` | 없음 |
| 18 | [ExampleScheduleExecute](src/ExampleScheduleExecute.py) | 스케줄러가 실행하는 업무, Worker 로그 확인 | 없음 |
| 19 | [ExampleScheduleDelete](src/ExampleScheduleDelete.py) | `FLX_Scheduler_Delete` | 없음 |
| 20 | [ExampleWebSocket](src/ExampleWebSocket.py) | `case="ws"`, `FLX_WS_*` 스트림 송수신 | 없음 |

먼저 1–6번을 읽고, `ExampleMysqlSetup`을 호출한 뒤 **7번 조회 → 8번 등록 → 발급된 ID로 9번 수정 → 7번 확인 → 10번 삭제 → 11번 트랜잭션** 순서로 진행하세요. 12~15번은 DB 없이 별도로 실행할 수 있습니다.

## 13~15. 비밀번호 해시와 토큰 실습

`fluxondemo` 데모 환경의 `demo_group/example_service`에 해당 예제의 `src`, `test`, `msg` 파일을 복사한 뒤 모듈을 배포하세요. 프런트엔드 [워크 모듈 예제](http://localhost:5173/examples)에서 번호를 선택합니다. 송신·수신 JSON이 화면에 표시되므로 실습 문자열과 이 예제로 발급받은 토큰을 사용하세요.

- **13번 [ExamplePassword](src/ExamplePassword.py)**는 [기본 요청](test/ExamplePassword.json)을 실행하면 `response_data.result.saved_hash`와 `verified=true`를 반환합니다. **불일치 입력**을 불러와 실행하면 `verified=false`입니다. 실행마다 새 salt로 해시를 만들며 계정이나 비밀번호를 저장하지 않습니다.
- **14번 [ExampleAuthToken](src/ExampleAuthToken.py)**는 [발급 요청](test/ExampleAuthToken.json)의 응답 최상위 `auth_token`을 사용합니다.
- **15번 [ExampleBusinessToken](src/ExampleBusinessToken.py)**은 [발급 요청](test/ExampleBusinessToken.json)의 `response_data.result.demo_token`을 사용합니다.

14번과 15번은 각 예제에서 다음 순서로 실행합니다.

1. **기본 입력**의 `action="issue"`로 발급하고 응답에서 위에 표시한 토큰을 복사합니다.
2. **조회 입력**을 선택하고 `demo_token`에 붙여 넣어 실행합니다. `response_data.result.payload`의 `subject`, `data.lesson`, `expire_at`을 확인합니다.
3. **갱신 입력**을 선택하고 원래 토큰을 `demo_token`에 붙여 넣어 실행합니다. 새 토큰으로 2번을 반복하면 늘어난 만료 시각을 확인할 수 있습니다.

실습 토큰은 발급 시 600초, 갱신 시 1200초 동안 유효합니다. 각 모듈은 자신이 발급한 실습 토큰만 조회·갱신하며 실제 로그인 업무나 접근 권한을 구성하지 않습니다.

## 16~20. 배치·스케줄·WebSocket 실습

- 이 다섯 예제는 `/examples` 화면에 아직 연결하지 않았습니다. 아래 요청 JSON으로 Gateway에 직접 보내고 결과는 Worker 로그에서 확인합니다.
- **16번 [ExampleBatch](src/ExampleBatch.py)**는 [요청](test/ExampleBatch.json)의 `case="batch"`로 실행합니다. 3초 간격으로 최대 10회 로그를 남기며, 매 처리 단위 전후에 `FLX_Check_Stop`으로 취소·종료 요청을 확인합니다. 진행 상태를 저장하지 않으므로 재실행하면 처음부터 셉니다.
- **17번 [ExampleScheduleSet](src/ExampleScheduleSet.py)**은 `first_after_min`분 뒤부터 2분 간격으로 세 번 18번을 실행하도록 일정을 등록합니다. 시각은 모두 **UTC**이며 종료 일시를 2시간 뒤로 제한합니다. 같은 대상으로 다시 등록하면 기존 일정을 수정하고 cid를 유지합니다.
- **18번 [ExampleScheduleExecute](src/ExampleScheduleExecute.py)**은 스케줄러가 호출하는 업무입니다. 실행 여부는 Worker 로그의 `스케줄 실습 실행`으로 확인합니다.
- **19번 [ExampleScheduleDelete](src/ExampleScheduleDelete.py)**는 17번 일정을 삭제합니다. 일정이 없어도 `deleted=true`이며, 이미 실행 대기열에 들어간 업무는 취소하지 않습니다. 실습 후에는 삭제를 실행하세요.
- **20번 [ExampleWebSocket](src/ExampleWebSocket.py)**은 `case="ws"` 연결에서만 동작합니다. 100바이트 바이너리를 보내면 앞 10바이트를 ASCII 문자열로 돌려주고, 입력이 끝나면 종료합니다. 일반 work 요청은 `ret_code=10`입니다.

## 요청 보내기

아래 명령은 저장소의 `backend` 폴더에서 실행합니다. Gateway 주소는 자신의 로컬 포트에 맞춥니다.

```sh
curl -X POST http://localhost:8100/v10/api \
  -H 'Content-Type: application/json' \
  --data-binary @demo_group/example_service/test/ExampleEcho.json
```

기본 요청의 구조는 다음과 같습니다.

```json
{
  "case": "work",
  "com_code": "fluxondemo",
  "group": "demo_group",
  "service": "example_service",
  "call": "ExampleEcho",
  "c_code": "KOR",
  "cache_sec": 0,
  "wait_sec": 10,
  "request_data": {"message_1": "안녕하세요, Fluxon!", "message_2": "메시지 반환 테스트입니다."}
}
```

`request_data`가 모듈의 입력입니다. `response_data.result`는 출력, `response_data.ret_code`·`ret_msg`는 업무 결과입니다. 예제 요청은 반복 실습 시 이전 결과가 재사용되지 않도록 Gateway 캐시를 0으로 둡니다.

아래에서 설명하는 `result`는 **최종 응답의 `response_data.result`**입니다. Gateway가 먼저 `accepted`·`pending`을 반환할 수도 있으며, 그 경우 같은 `cid`로 결과를 조회해야 합니다. HTTP 응답을 받은 것만으로 업무 성공을 판단하지 마세요.

## 1–6. DB 없는 기본 예제

### 1. ExampleEcho: 받은 메시지 반환

- [기본 요청](test/ExampleEcho.json)을 실행하면 `ret_code=0`과 함께 `result` 객체에 두 메시지와 `local_var`가 반환됩니다.
- 필수 입력 `message_1`의 공백과 줄바꿈은 유지됩니다. 문자열이 아니거나 공백뿐이면 `ret_code=10`, 1000자를 넘으면 `11`입니다. `message_2`는 선택입니다.
- 빈 값 검사는 기본 요청에서 `message_1`을 `"   "`로 바꿔 실행합니다. [필수 키 누락 요청](test/cases/ExampleEcho.empty.json)은 Gateway `error_code=4325`를 반환합니다.

### 2. ExampleValidation: 키 존재와 값 검사 구분

- [기본 요청](test/ExampleValidation.json): `{"name":"입문자","quantity":2}` → `result={"name":"입문자","quantity":2}`
- 필수 키 누락은 `FLX_Check_Request_Data`에서 Gateway `error_code=4325`로 끝납니다.
- 키가 있으면 이름은 앞뒤 공백 제거 후 1–40자, 수량은 1–100의 정수인지 업무 코드로 검사합니다. 이름 오류는 `ret_code=10`, 수량 오류는 `11`입니다. `true`와 숫자 문자열은 정수로 인정하지 않습니다.
- [누락 요청](test/cases/ExampleValidation.missing.json)과 [범위 오류](test/cases/ExampleValidation.invalid.json)의 응답 계층을 비교하세요.

### 3. ExampleTypeConversion: 타입 변환

- [기본 요청](test/ExampleTypeConversion.json): `{"quantity":"2","enabled":"true","unit_price":"1000"}` → `result={"quantity":2,"enabled":true,"unit_price":1000}`
- `FLX_Check_Request_Data`는 요청 dict 안의 값을 바꾸고, `FLX_Type_Convert(..., data_set=...)`는 지정한 dict의 값을 바꿉니다.
- 변환 실패는 Gateway 오류입니다. 잘못된 불리언 문자열은 `4326`, 숫자 변환 실패는 `4327`입니다. 변환 후 수량·단가 범위 오류는 업무 코드 `10`·`11`입니다.
- 변환은 엄격한 업무 검증과 다릅니다. Python의 `int(1.9)`는 1이 됩니다. 실제 등록·수정처럼 원래 입력 타입을 엄격히 검사해야 할 때 변환만으로 검사하지 마세요.

### 4. ExampleResponse: 응답과 메시지

- [기본 요청](test/ExampleResponse.json): `outcome="success"` → `ret_code=0`, `result={"greeting":"입문자"}`, 이름이 포함된 메시지
- [실패 요청](test/cases/ExampleResponse.failure.json): `outcome="failure"` → `ret_code=10`, `result=null`
- [영어 요청](test/cases/ExampleResponse.usa.json): `c_code="USA"` → 같은 코드의 영어 메시지
- 이름 오류는 `11`, 잘못된 outcome은 `12`입니다. `FLX_Return_Error`도 **업무** `ret_code/ret_msg`를 반환합니다. 최상위 `error_code`를 만드는 함수로 혼동하지 마세요.
- 반환 함수는 현재 작업을 즉시 끝냅니다. DB 작업에서는 응답 전에 트랜잭션 처리를 끝내고, 응답으로 작업이 종료되더라도 세션이 반환되는지 확인합니다. 아래 자동화 검증에서 모듈별 확인 범위를 설명합니다.

### 5. ExampleConfig: 공개 설정 읽기

- [기본 요청](test/ExampleConfig.json): `{}` → `result={"title":"Fluxon 워크 모듈 입문","currency":"KRW","unit_price":1000}`
- [examples_lesson.json](svc_info/examples_lesson.json)에서 전체 설정을 읽고 `lesson.title`처럼 중첩 값을 꺼냅니다.
- 파일은 서비스 → 그룹 → 회사 범위로 검색합니다. 입력으로 임의 파일명을 받지 않으며 공개 실습 항목만 반환합니다. 비밀값을 넣지 마세요.
- `FLX_Get_Info_Read`에서 설정 파일을 찾지 못하면 Gateway `error_code=4221`이 반환됩니다. `FLX_Get_Info_Values`에서 요청한 설정 키를 찾지 못하면 `error_code=4217`이 반환됩니다.

### 6. ExampleCommon: 공통 함수·객체

- [기본 요청](test/ExampleCommon.json): `{"unit_price":1000,"quantity":2}` → `result={"currency":"KRW","total_case_1":2000,"total_case_2":2000,"total_case_3":2000,"total_case_4":2000}`
- [examples_common.py](svc_common/examples_common.py)의 `calculate_total` 함수를 호출하고 `get_currency` 함수에서 통화 코드를 읽습니다.
- `total_case_1`·`total_case_2`는 서비스 공통 함수, `total_case_3`·`total_case_4`는 그룹 공통 함수를 각각 직접 호출하거나 객체로 가져와 계산한 값입니다. 단가 오류는 `ret_code=10`, 수량 오류는 `11`입니다.

## 7–11. MySQL 실습 준비

MySQL 풀 이름은 `MySQL`, 스키마는 워커의 `FLX_Get_Property_Default_StorageName`입니다. DB 준비 모듈 [ExampleMysqlSetup.py](src/ExampleMysqlSetup.py)가 [ExampleMysqlSetup_0.sql](sql/ExampleMysqlSetup_0.sql)을 읽어 실습 테이블을 생성합니다. SQL의 `{schema_name}`에는 워커의 기본 저장소 이름이 들어갑니다.

1. 사용하는 DB가 실습용인지 확인합니다.
2. 아래 배포 안내에 따라 그룹 공통 모듈 `flx_work_com`과 `ExampleMysqlSetup`·SQL·메시지를 반영합니다.
3. Gateway에 [ExampleMysqlSetup 요청](test/ExampleMysqlSetup.json)을 보냅니다. 입력 `request_data`는 빈 객체입니다.
4. 최종 응답의 `error_code=0`, `response_data.ret_code=0`과 준비 완료 메시지를 확인한 후 7–11번을 진행합니다.

`backend` 폴더에서 호출하는 예시입니다. 이 명령은 실제 실습 DB에 테이블을 생성하므로 대상 환경을 확인하고 실행하세요.

```sh
curl -X POST http://localhost:8100/v10/api \
  -H 'Content-Type: application/json' \
  --data-binary @demo_group/example_service/test/ExampleMysqlSetup.json
```

성공하면 `response_data`에 다음 값이 담깁니다.

```json
{
  "ret_code": 0,
  "ret_msg": "실습 테이블 준비를 완료했습니다.",
  "result": { "table": "getting_started_example_items" }
}
```

`CREATE TABLE IF NOT EXISTS`이므로 반복 실행해도 기존 행과 ID를 유지합니다. 초기 데이터를 추가하거나 테이블을 삭제하지 않습니다. 기존 테이블의 잘못된 구조를 수정하는 마이그레이션도 아니므로 구조가 다르면 별도로 점검하세요. DB 스키마 자체는 미리 존재해야 합니다.

준비 모듈에는 CREATE 권한, 7–11번에는 SELECT·INSERT·UPDATE·DELETE 권한이 필요합니다. 다른 예제가 준비 모듈을 자동 호출하지 않으므로 직접 한 번 실행하세요. MySQL DDL은 암시적으로 commit되며 이후 오류가 나도 생성한 테이블이 rollback으로 사라지는 것은 아닙니다. 세션은 성공·실패 모두 반환합니다.

### 7. ExampleMySqlSelect: 세 가지 조회

- [기본 요청](test/ExampleMySqlSelect.json): `{"id":1,"limit":10}`
- `all_items`에는 전체 목록을, `items`에는 `limit`만큼 제한한 목록을 담습니다.
- 단건: `is_get_one=True` → `item` 객체, 대상 없으면 `{}`
- 개수: `is_scalar=True` → `total` 숫자
- 빈 테이블의 성공 결과는 `{"all_items":[],"items":[],"item":{},"total":0}`입니다. ID 오류는 `ret_code=10`, 조회 개수(1–50) 오류는 `11`입니다.
- 이 예제는 조회 API의 차이를 보여줍니다. 동시 변경 중 목록·개수의 일관성을 보장하는 별도 조회 정책은 다루지 않습니다.

### 8. ExampleMySqlInsert: ID 자동 발급

- [기본 요청](test/ExampleMySqlInsert.json): `{"name":"실습 노트","price":1000}` → `result={"id":발급된 정수}`
- 이름은 앞뒤 공백 제거 후 Python 문자 수 기준 1–80자, 가격은 0–2147483647의 정수로 검사합니다. 오류 코드는 이름 `11`, 가격 `12`입니다.
- SQL에서 ID를 생략하고 `is_get_last_id=True`로 같은 연결의 ID를 읽습니다. 정상 계약상 등록이 취소되면 성공으로 응답하지 않아야 합니다.
- SQL 실행·커밋이 실패하거나 DB가 발급한 ID가 유효하지 않으면 롤백한 뒤 원래 예외를 다시 던집니다. 업무 `ret_code`가 아니라 최상위 `error_code`로 전달되며, 성공 응답은 커밋한 경우에만 반환합니다. 세션은 `finally`에서 직접 반환합니다.
- 다음 수정·삭제 실습 전에는 조회로 해당 ID와 등록 내용을 확인하세요. 예제 요청의 ID 1이나 성공 응답만으로는 저장 여부를 판단할 수 없습니다.

### 9. ExampleMySqlUpdate: 대상 확인 후 수정

- [기본 요청](test/ExampleMySqlUpdate.json): `{"id":1,"name":"수정한 실습 노트","price":2000}` → `result={"id":1}`
- ID 오류는 `13`, 이름·가격 오류는 `11`·`12`, 대상 행이 없으면 롤백 후 `10`입니다. SQL 처리 중 예외는 롤백한 뒤 다시 던져 최상위 `error_code`로 전달합니다. 세션은 `finally`에서 직접 반환합니다.
- `FOR UPDATE`로 대상 행을 확인한 뒤 같은 트랜잭션에서 수정합니다. 값이 원래와 같아도 대상이 있으면 성공입니다. 잠금은 InnoDB의 실제 동작이며 SQLite 모의 테스트에서는 검증하지 않습니다.

### 10. ExampleMySqlDelete: 한 행 삭제

- [기본 요청](test/ExampleMySqlDelete.json): `{"id":1}` → `result={"id":1}`
- `FLX_Other_Query_Load`로 `ExampleMySqlUpdate_0.sql`을 재사용합니다. Delete를 배포할 때 이 SQL도 필요합니다.
- 삭제할 ID의 값이 유효하지 않으면 `11`, 대상이 없으면 `10`, SQL 파일이 누락되면 `99`, 처리 중 예외가 발생하면 `12`입니다. `WHERE id = :id`로 요청한 행만 삭제합니다.

### 11. ExampleTransaction: 두 등록을 한 작업으로 처리

- [기본 요청](test/ExampleTransaction.json)은 두 행을 함께 저장합니다. 커밋에 성공하면 `ret_code=0`, `result.committed=true`와 등록 ID 두 개를 반환합니다.
- [롤백 요청](test/cases/ExampleTransaction.rollback.json)은 두 행을 함께 취소합니다. 이전 데이터는 유지됩니다. 결과는 `ret_code=10`, `result={"committed":false,"ids":[],"request_key":...}`입니다. SQL 처리 중 예외나 유효하지 않은 ID는 롤백한 뒤 다시 던져 최상위 `error_code`로 전달합니다. 세션은 `finally`에서 직접 반환합니다.
- boolean이 아닌 simulate_failure는 `ret_code=11`입니다. `request_key`는 이번 실습의 로그·데이터 구분용 UUID이며 중복 등록 방지 키는 아닙니다.
- 이 예제의 일반 INSERT rollback과 테이블 DROP/CREATE의 암시적 commit은 다릅니다. DDL을 같은 방식으로 복원할 수 있다고 생각하지 마세요.

## 12. ExampleDelayedResult: 결과 폴링

[기본 요청](test/ExampleDelayedResult.json)은 `delay_sec=3`, `wait_sec=1`로 보냅니다. 워크 모듈은 DB 없이 3초를 기다리고 `result={"request_key":"UUID","delay_sec":3}`을 반환합니다. 필드 검사에서 정수 변환을 요청합니다. 변환 후 1–15초 범위를 벗어나면 `ret_code=10`입니다. API 레퍼런스 기준으로 필수 키가 누락되면 `error_code=4325`, 정수 변환에 실패하면 `error_code=4327`입니다.

Gateway가 먼저 `accepted` 또는 `pending`과 `cid`를 반환하면 다음 요청을 같은 Gateway로 보냅니다. 아래 cid는 **처음 응답에서 받은 실제 값으로 바꿉니다.** 워크 모듈의 `request_key`와 Gateway의 `cid`는 다릅니다.

```json
{
  "case": "result",
  "com_code": "fluxondemo",
  "cid": "처음 응답에서 받은 cid",
  "cache_sec": 0,
  "wait_sec": 1
}
```

`pending`이면 같은 cid로 결과만 다시 조회합니다. **원래 work 요청을 다시 보내지 않습니다.** 실행 타이밍에 따라 최초 응답부터 최종 결과가 올 수도 있습니다. accepted/pending/cid는 Gateway가 만들며 워크 모듈은 최종 업무 결과만 반환합니다.

자동 폴링 클라이언트로 호출할 때는 `waitMode=poll`을 사용하세요. 클라이언트의 응답 대기 중단과 서버 작업 취소는 별개입니다. 이 모듈은 서버 취소 API 예제가 아닙니다.

## 빌드·배포

아래는 기본 데모 컨테이너 이름과 tester 경로 기준입니다. **파일 반영 후** 실행하세요. 이 명령은 로컬 저장소를 워커로 복사하지 않습니다. 준비 모듈이 사용하는 그룹 공통 함수와 기본 예제의 서비스 공통 함수를 먼저 빌드합니다.

```sh
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py com_build fluxondemo/demo_group/svc_common/flx_work_com.py
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py com_build fluxondemo/demo_group/example_service/svc_common/examples_common.py
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py com_build fluxondemo/demo_group/svc_common/examples_group_common.py
```

워크 모듈은 다음 명령으로 각각 배포합니다. 배포 후 위 Gateway 요청으로 `ExampleMysqlSetup`을 실행해 테이블을 준비합니다. 배포와 업무 호출은 별개입니다.

```sh
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleMysqlSetup deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleEcho deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleValidation deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleTypeConversion deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleResponse deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleConfig deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleCommon deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleMySqlSelect deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleMySqlInsert deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleMySqlUpdate deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleMySqlDelete deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleTransaction deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleDelayedResult deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExamplePassword deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleAuthToken deploy
docker exec fluxon-demo-worker-fluxondemo-v10 python /app/tester.py fluxondemo demo_group example_service ExampleBusinessToken deploy
```

배포 대상의 **회사·그룹·서비스를 명시한 위 명령**을 사용하세요. SQL·메시지·공개 설정·공통 모듈도 함께 반영하고 워커 Logs에서 결과를 확인합니다.

## 자동화 검증

8번 등록, 9번 대상 없는 수정, 11번 트랜잭션 결과에 있던 결함은 수정했습니다. 이전의 결함 재현 검사(`test_current_*`)는 응답과 SQLite에 실제로 남은 행이 일치하는지 확인하는 회귀 검사로 바꿨습니다. 실패·오류·건너뜀은 따로 기록합니다.

7–11번과 준비 모듈은 모두 `finally`에서 `FLX_MySql_Release_Session`으로 세션을 직접 반환합니다. 모의 검사는 이 호출과 트랜잭션 종료·저장 결과를 확인합니다. 테스트 종료 시 SQLite 연결을 닫는 동작은 실제 워커의 세션 회수를 보증하지 않으므로, 실제 워커 배포 후 회수 여부는 별도로 확인합니다.

준비 모듈은 실패를 업무 오류 `ret_code=10`으로 바꿔 화면에 안내하고, 8·9·11번은 예상하지 못한 DB 예외를 다시 던져 `error_code`로 전달합니다. 준비 단계는 입문자가 바로 원인을 읽을 수 있도록 업무 메시지를 쓰고, 쓰기 예제는 원래 예외를 보존하기 위해 이렇게 구분했습니다.

`backend` 폴더에서 기본 예제 15개와 준비 모듈을 검사합니다.

```sh
python3 -B -m unittest discover -s tests -p test_examples.py -v
```

전체 기존 예제까지 검사하려면 다음 명령을 사용합니다.

```sh
python3 -B -m unittest discover -s tests -v
```

검증은 `work_lib` 모의 구현·메모리 SQLite로 실행합니다. 지연은 mock하므로 실제로 기다리지 않습니다. 테이블 준비·반복 준비 시 데이터 보존·명시적인 세션 반환 호출과 입력 경계, 메시지 키, 값 바인딩, 대상 없음, last_id 누락, commit/rollback 실패를 검사합니다. 개발 저장소 루트에 `backend/temp/work_lib.pyi`가 있으면 API 이름·키워드 인자도 대조합니다. 이 파일은 런타임 구현이 아니며 배포 필수 파일도 아닙니다.

실제 Gateway의 cid 발급·폴링, 워커 배포, MySQL 잠금·동시성 검증은 별도입니다. 이 테스트가 실제 DB를 초기화하거나 배포하지 않습니다.
