from fastapi import FastAPI, APIRouter
from typing import Union
# 这里是数据相关的路由，包含数据下载、创建、上传和删除等接口
router = APIRouter(prefix="/v1/data", tags=["data"])

@router.post("/download")
async def download_data():
    pass

@router.post("/create")
async def create_data():
    pass

@router.post("/upload")
async def upload_data():
    pass

@router.post("/delete")
async def delete_data():
    pass