"""18. 스케줄러가 정해진 시각에 실행하는 업무입니다. 17번에서 등록합니다."""

from work_lib import *

import time


class ExampleScheduleExecute(FLXWork):
    def __init__(self, **args):
        super().__init__(**args)

    def FLX_Main_Field_Check(self):
        # 스케줄러가 빈 request_data로 호출합니다.
        pass

    def FLX_Main_Work_Start(self):
        # 실행 확인용으로 3초 간격 로그를 최대 5회 남깁니다.
        # 결과는 호출한 화면이 아니라 Worker 로그에서 확인합니다.
        max_count = 5
        interval_sec = 3
        count = 0
        while count < max_count:
            self.FLX_Check_Stop()

            count += 1
            self.FLX_LOG(INFO, f"스케줄 실습 실행: count={count}/{max_count}")
            time.sleep(interval_sec)

            self.FLX_Check_Stop()

        self.FLX_Return_Normal(
            _return={"count": count}, ret_msg="스케줄 실습 업무를 완료했습니다."
        )
