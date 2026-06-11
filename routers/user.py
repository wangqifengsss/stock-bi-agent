import traceback

from fastapi import FastAPI, APIRouter  # type: ignore

import services.user as user_service
from models.data_models import RequestForUserLogin, BasicResponse, RequestForUserRegister, RequestForUserResetPassword, \
    RequestForUserChangeInfo

router = APIRouter(prefix="/v1/users", tags=["users"])

# 用户登录接口，客户端提供用户名和密码，验证成功返回 200，失败返回 400
@router.post("/login")
def user_login(req: RequestForUserLogin) -> BasicResponse:
    try:
        if user_service.user_login(req.user_name, req.password):
            return BasicResponse(code=200, message="用户登陆成功", data=[])
        else:
            return BasicResponse(code=400, message="用户名或密码错误", data=[])
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])

# 用户注册接口，客户端提供用户名、密码和角色，注册成功返回 200，失败返回 400（用户名已存在）
@router.post("/register")
def user_register(req: RequestForUserRegister) -> BasicResponse:
    try:
        if user_service.user_register(req.user_name, req.password, req.user_role):
            return BasicResponse(code=200, message="用户注册成功", data=[])
        else:
            return BasicResponse(code=400, message="用户名已存在", data=[])
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])

#用户重置密码接口，客户端提供用户名、旧密码和新密码，验证旧密码正确后更新为新密码，成功返回 200，失败返回 400（用户名或旧密码错误）
@router.post("/reset-password")
def user_reset_password(req: RequestForUserResetPassword) -> BasicResponse:
    try:
        if not user_service.user_login(req.user_name, req.password):
            return BasicResponse(code=400, message="用户名或密码错误", data=[])
        else:
            if user_service.user_reset_password(req.user_name, req.new_password):
                return BasicResponse(code=200, message="密码重置成功", data=[])
            else:
                return BasicResponse(code=200, message="密码重置失败", data=[])
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])

# 获取用户信息接口，客户端提供用户名，返回该用户的基本信息（用户名、角色、状态等），成功返回 200，失败返回 400（用户不存在）
@router.post("/info")
def user_info(user_name: str) -> BasicResponse:
    try:
        if not user_service.check_user_exists(user_name):
            return BasicResponse(code=400, message="用户不存在", data=[])
        else:
            return BasicResponse(code=200, message="获取用户信息成功",
                                 data=user_service.get_user_info(user_name=user_name))
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])

# 修改用户信息接口，客户端提供用户名和要修改的信息（角色、状态等），验证用户存在后更新信息，成功返回 200，失败返回 400（用户不存在）
@router.post("/reset-info")
def user_reset_info(req: RequestForUserChangeInfo) -> BasicResponse:
    try:
        if not user_service.check_user_exists(req.user_name):
            return BasicResponse(code=400, message="用户不存在", data=[])
        else:
            if req.user_role:
                user_service.alter_user_role(req.user_name, req.user_role)

            if req.status:
                user_service.alter_user_status(req.user_name, req.status)

            return BasicResponse(code=200, message="用户信息修改成功", data=[])
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])

# 删除用户接口，客户端提供用户名，验证用户存在后删除该用户，成功返回 200，失败返回 400（用户不存在）
@router.post("/delete")
def user_delete(user_name: str) -> BasicResponse:
    try:
        if not user_service.check_user_exists(user_name):
            return BasicResponse(code=400, message="用户不存在", data=[])
        else:
            user_service.user_delete(user_name)
            return BasicResponse(code=200, message="用户删除成功", data=[])
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])

# 列举用户接口，返回所有用户的基本信息列表，成功返回 200，失败返回 400
@router.post("/list")
def user_list() -> BasicResponse:
    try:
        return BasicResponse(code=200, message="ok", data=user_service.list_users())
    except Exception as e:
        return BasicResponse(code=404, message=traceback.format_exc(), data=[])
