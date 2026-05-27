"""
灵感盒子 API — 给自己的脑子开个接口
存想法碎片、随机取一条、按标签筛选
"""
import json
import uuid
import random
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="灵感盒子",
    description="存想法碎片的地方。发一句灵感、随机取一条、按标签翻。",
    version="0.1.0",
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

DATA_FILE = Path(__file__).parent / "ideas.json"


def load_ideas() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_ideas(ideas: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(ideas, ensure_ascii=False, indent=2), encoding="utf-8")


class NewIdea(BaseModel):
    content: str = Field(..., description="想法内容", examples=["把个人主页的背景换成翻动的书页"])
    tag: str = Field(default="杂", description="标签分类", examples=["设计"])


@app.get("/", summary="欢迎页", description="看一眼 API 还活着没")
def root():
    return {"name": "灵感盒子", "message": "POST /ideas 存想法 · GET /ideas/random 取一条"}


@app.post("/ideas", summary="存入一条灵感", description="丢一个想法进来，自动记时间、给编号")
def add_idea(idea: NewIdea):
    ideas = load_ideas()
    item = {
        "id": uuid.uuid4().hex[:8],
        "content": idea.content,
        "tag": idea.tag,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    ideas.append(item)
    save_ideas(ideas)
    return {"ok": True, "idea": item}


@app.get("/ideas", summary="查看所有灵感", description="列出全部想法，也可以按标签筛")
def list_ideas(
    tag: str = Query(
        default=None,
        description="想筛哪个标签？比如「设计」「游戏」「杂」。不填就列出全部。",
    ),
):
    ideas = load_ideas()
    if tag:
        ideas = [i for i in ideas if i["tag"] == tag]
    return {"count": len(ideas), "ideas": ideas}


@app.get("/ideas/random", summary="随机来一条", description="不知道看什么？让盒子帮你挑")
def random_idea():
    ideas = load_ideas()
    if not ideas:
        return {"ok": False, "message": "盒子是空的，先 POST /ideas 存点东西吧"}
    return {"ok": True, "idea": random.choice(ideas)}


@app.get("/tags", summary="所有标签", description="看看你都用过哪些标签")
def list_tags():
    ideas = load_ideas()
    tags = sorted(set(i["tag"] for i in ideas))
    return {"tags": tags}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
