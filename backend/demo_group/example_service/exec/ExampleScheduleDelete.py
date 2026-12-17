"""19. 17번에서 등록한 ExampleScheduleExecute 일정을 삭제합니다."""

from work_lib import *


class ExampleScheduleDelete(FLXWork):
    def __init__(self, **args):
        super().__init__(**args)

    def FLX_Main_Field_Check(self):
        # 입력이 없는 예제입니다. 삭제 대상은 코드에 고정했습니다.
        pass

    def FLX_Main_Work_Start(self):
        # 일정이 이미 없어도 True입니다. 이미 실행 대기열에 들어간 업무는 취소하지 않습니다.
        deleted = self.FLX_Scheduler_Delete(
            group="demo_group", service="example_service", call="ExampleScheduleExecute"
        )
        self.FLX_Return_Normal(
            _return={"deleted": deleted}, ret_msg="실습 일정을 삭제했습니다."
        )
