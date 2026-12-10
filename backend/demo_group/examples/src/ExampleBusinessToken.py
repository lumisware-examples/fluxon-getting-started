"""15. 데모 업무용 토큰의 발급, 조회, 갱신을 연습합니다."""

from work_lib import FLXWork


class ExampleBusinessToken(FLXWork):
    def FLX_Main_Field_Check(self):
        self.FLX_Check_Request_Data("action")

    def FLX_Main_Work_Start(self):
        if self.FLX_Get_Property_ComCode != "fluxondemo":
            self.FLX_Return_Error(
                ret_code=12, ret_msg="fluxondemo 회사의 실습 환경에서 실행하세요."
            )

        demo_subject = "fluxon-getting-started-work"
        demo_data = {"lesson": "hash-tokens"}
        action = self.FLX_Get_Request_Data("action")
        if action == "issue":
            # 업무용 토큰 문자열을 반환 데이터에 직접 담습니다.
            token = self.FLX_Other_Token_Create(
                demo_subject, demo_data, ttl_seconds=600
            )
            self.FLX_Return_Normal(
                {"action": action, "demo_token": token},
                ret_msg="실습 업무용 토큰을 발급했습니다.",
            )

        if action not in ("read", "renew"):
            self.FLX_Return_Error(
                ret_code=10, ret_msg="action에 issue, read 또는 renew를 입력하세요."
            )

        token = self.FLX_Get_Request_Data("demo_token")
        if not isinstance(token, str) or not token or len(token) > 2048:
            self.FLX_Return_Error(
                ret_code=11, ret_msg="발급받은 실습 토큰을 demo_token에 넣으세요."
            )

        payload = self.FLX_Get_Token_Payload(token=token)
        if payload.get("subject") != demo_subject or payload.get("data") != demo_data:
            self.FLX_Return_Error(
                ret_code=13, ret_msg="이 예제에서 발급한 실습 토큰을 사용하세요."
            )

        if action == "read":
            self.FLX_Return_Normal(
                {"action": action, "payload": payload},
                ret_msg="토큰 내용을 조회했습니다.",
            )

        renewed = self.FLX_Other_Token_Update(token, ttl_seconds=1200)
        self.FLX_Return_Normal(
            {"action": action, "demo_token": renewed},
            ret_msg="토큰을 갱신했습니다. result.demo_token을 확인하세요.",
        )
