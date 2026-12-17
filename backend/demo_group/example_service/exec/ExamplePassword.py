"""13. 입력 두 개로 비밀번호 해시 생성과 검증을 연습합니다."""

from work_lib import FLXWork


class ExamplePassword(FLXWork):
    def __init__(self, **args):
        super().__init__(**args)

    def FLX_Main_Field_Check(self):
        self.FLX_Check_Request_Data("demo_password")
        self.FLX_Check_Request_Data("candidate")

    def FLX_Main_Work_Start(self):
        password = self.FLX_Get_Request_Data("demo_password")
        candidate = self.FLX_Get_Request_Data("candidate")
        if not all(
            isinstance(value, str) and 1 <= len(value) <= 128
            for value in (password, candidate)
        ):
            self.FLX_Return_Error(
                ret_code=10, ret_msg="실습 문자열을 1–128자로 입력하세요."
            )

        # 계정 저장은 생략하고 한 요청에서 저장용 해시 생성과 입력 검증을 비교합니다.
        saved_hash = self.FLX_Hash_Password(password)
        verified = self.FLX_Verify_Password(candidate, saved_hash)
        self.FLX_Return_Normal(
            {"saved_hash": saved_hash, "verified": verified},
            ret_msg="해시 검증을 마쳤습니다.",
        )
