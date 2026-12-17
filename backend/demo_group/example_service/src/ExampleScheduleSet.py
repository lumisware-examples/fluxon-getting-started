"""17. ExampleScheduleExecute를 몇 분 뒤부터 실행하도록 일정을 등록합니다."""

from work_lib import *

from datetime import datetime, timedelta, timezone


class ExampleScheduleSet(FLXWork):
    def __init__(self, **args):
        super().__init__(**args)

    def FLX_Main_Field_Check(self):
        self.FLX_Check_Request_Data("first_after_min", int)

    def FLX_Main_Work_Start(self):
        first_after_min = self.FLX_Get_Request_Data("first_after_min")
        if type(first_after_min) is not int or not 1 <= first_after_min <= 30:
            self.FLX_Return_Error(
                ret_code=10, ret_msg="첫 실행은 1–30분 뒤의 정수로 입력하세요."
            )

        # 스케줄러의 시각은 모두 UTC입니다. 한국 시간(KST)에서 9시간을 뺀 값입니다.
        now = datetime.now(timezone.utc)
        # 첫 실행 시각부터 2분 간격으로 세 번 실행합니다. HH:MM 형식만 사용합니다.
        fixed_times = [
            (now + timedelta(minutes=first_after_min + 2 * index)).strftime("%H:%M")
            for index in range(3)
        ]
        # 매일 같은 시각에 반복되지 않도록 종료 일시를 2시간 뒤로 제한합니다.
        # 일시는 시 단위(yyyy.mm.dd hh)이므로 시작은 현재 시각의 정각입니다.
        start_at = now.strftime("%Y.%m.%d %H")
        stop_at = (now + timedelta(hours=2)).strftime("%Y.%m.%d %H")

        # 요일 조건과 시각 조건을 하나씩 지정합니다. 0은 일요일, 6은 토요일입니다.
        rule = self.FLX_Scheduler_Rule(
            weekdays=[0, 1, 2, 3, 4, 5, 6], fixed_times=fixed_times
        )
        # 같은 그룹·서비스·업무로 다시 등록하면 기존 일정을 수정하고 cid를 유지합니다.
        schedule_cid = self.FLX_Scheduler_Registry(
            group="demo_group",
            service="example_service",
            call="ExampleScheduleExecute",
            start_at=start_at,
            stop_at=stop_at,
            rule=rule,
        )
        self.FLX_LOG(
            INFO,
            f"스케줄 실습 등록: cid={schedule_cid}, fixed_times={fixed_times}, stop_at={stop_at}",
        )

        response = {
            "schedule_cid": schedule_cid,
            "fixed_times_utc": fixed_times,
            "start_at": start_at,
            "stop_at": stop_at,
        }
        self.FLX_Return_Normal(_return=response, ret_msg="실습 일정을 등록했습니다.")
