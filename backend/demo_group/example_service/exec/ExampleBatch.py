"""16. 배치로 실행하며 취소·종료 신호를 안전한 지점에서 확인합니다."""

from work_lib import *

import time


class ExampleBatch(FLXWork):
    def __init__(self, **args):
        super().__init__(**args)

    def FLX_Main_Field_Check(self):
        # 입력이 없는 예제입니다. request_data는 빈 객체로 보냅니다.
        pass

    def FLX_Main_Work_Start(self):
        # 3초 간격으로 최대 10회 로그를 남깁니다. 진행 상태를 저장하지 않으므로
        # 종료 후 다시 실행되면 처음부터 셉니다.
        max_count = 10
        interval_sec = 3
        count = 0
        while count < max_count:
            # 처리 단위를 시작하기 전에 취소·종료 요청을 확인합니다.
            # 요청이 있으면 이 호출에서 작업이 끝나므로 이후 코드는 실행되지 않습니다.
            self.FLX_Check_Stop()

            count += 1
            self.FLX_LOG(INFO, f"배치 실습 진행: count={count}/{max_count}")
            time.sleep(interval_sec)

            # 실제 업무라면 이번 처리 결과를 저장한 뒤 다시 확인합니다.
            self.FLX_Check_Stop()

        self.FLX_Return_Normal(
            _return={"count": count}, ret_msg="배치 실습을 완료했습니다."
        )
