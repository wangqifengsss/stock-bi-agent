import os
import dotenv

dotenv.load_dotenv()  # 加载 .env 文件中的环境变量

# https://bailian.console.aliyun.com/?tab=model#/api-key
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
os.environ["OPENAI_MODEL"] = "qwen-max"
os.environ["OPENAI_VISON_MODEL"] = "qwen-vl"

import uvicorn
from fastapi import FastAPI  # type: ignore
from routers.user import router as user_routers
from routers.chat import router as chat_routers
from routers.data import router as data_routers
from routers.stock import router as stock_routers

from api.autostock import app as stock_app

app = FastAPI()


@app.get("/v1/healthy")
def read_healthy():
    pass

# 自定义的服务接口
app.include_router(user_routers)# 将 user_routers 中定义的路由注册到 FastAPI 应用中，前缀为 /v1/user，标签为 user
app.include_router(chat_routers)
app.include_router(data_routers)
app.include_router(stock_routers)

app.mount("/stock", stock_app) # 将 stock_app 挂载到 /stock 路径下

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    # uvicorn main_server:app
