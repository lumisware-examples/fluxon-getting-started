"""20. WebSocket으로 받은 100바이트 입력의 앞 10바이트를 ASCII로 돌려줍니다."""

from work_lib import *


class ExampleWebSocket(FLXWork):
    def __init__(self, **args):
        super().__init__(**args)

    def FLX_Main_Field_Check(self):
        # case="ws"로 연결한 요청만 처리합니다. 일반 work 요청은 업무 오류로 끝냅니다.
        if not self.FLX_WS_Is_Stream():
            self.FLX_Return_Error(ret_code=10, ret_msg="WebSocket으로 연결해 호출하세요.")

    def FLX_Main_Work_Start(self):
        chunk_size = 100
        prefix_size = 10

        # 스트림을 시작하고 연결 준비를 먼저 알립니다.
        self.FLX_WS_Start_Stream()
        self.FLX_WS_Send({"event": "connected"}, ret_msg="WebSocket 연결을 준비했습니다.")

        while True:
            self.FLX_Check_Stop()

            # 1초 동안 입력이 없으면 None입니다. 입력이 끝났으면 반복을 마칩니다.
            chunk = self.FLX_WS_Recv_Raw(timeout=1.0)
            if chunk is None:
                if self.FLX_WS_Input_Ended():
                    break
                continue

            if len(chunk) != chunk_size:
                self.FLX_Return_Error(ret_code=11, ret_msg="100바이트 바이너리 데이터를 보내세요.")
            prefix = chunk[:prefix_size]
            # 출력 가능한 ASCII(32~126)만 문자열로 바꿉니다.
            if any(value < 32 or value > 126 for value in prefix):
                self.FLX_Return_Error(ret_code=12, ret_msg="앞 10바이트는 출력 가능한 ASCII여야 합니다.")
            text = prefix.decode("ascii")
            self.FLX_LOG(INFO, f"WebSocket 실습 수신: {text}")

            result = {"event": "echo", "ascii": text}
            # 같은 입력이 다시 전달될 수 있으므로 input_id로 중복을 구분합니다.
            input_id = self.FLX_WS_Input_Id()
            if input_id is not None:
                result["input_id"] = input_id
            if not self.FLX_WS_Send(result, ret_msg=""):
                self.FLX_Return_Error(ret_code=13, ret_msg="WebSocket 응답을 보내지 못했습니다.")
            # 응답을 보낸 뒤에 입력 처리를 확인(ack)합니다.
            if input_id is not None:
                self.FLX_WS_Ack_Input()

        self.FLX_Return_Normal(
            _return={"event": "closed"}, ret_msg="WebSocket 실습을 종료했습니다."
        )
