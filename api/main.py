"""
IxDL Agent Answer — FastAPI 封装

把 SKILL.md 作为 system prompt 注入，调用 DeepSeek API 回答交互设计问题。
启动: uvicorn api.main:app --reload
文档: http://localhost:8000/docs
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import AsyncGenerator, Dict, Optional, Union

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from openai import OpenAI
from pydantic import BaseModel, Field

# ── 加载环境变量 ──────────────────────────────────────────────
load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
API_BASE = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com")
MODEL = os.getenv("MODEL", "deepseek-chat")
KNOWLEDGE_BASE_PATH = os.getenv("KNOWLEDGE_BASE_PATH", "")

# ── 路径解析 ──────────────────────────────────────────────────
SKILL_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"

# ── 构建 system prompt ────────────────────────────────────────

def _load_skill_md() -> str:
    if not SKILL_MD.exists():
        raise FileNotFoundError(f"SKILL.md not found at {SKILL_MD}")
    return SKILL_MD.read_text(encoding="utf-8")


def _load_knowledge_base(base_path: str) -> Dict[str, str]:
    chapters = {}
    kb = Path(base_path)
    if not kb.exists():
        return chapters

    chapters_dir = kb / "chapters"
    if chapters_dir.is_dir():
        for f in sorted(chapters_dir.glob("ch*.md")):
            chapters[f.name] = f.read_text(encoding="utf-8")

    for name in ["glossary.md", "patterns.md", "cheatsheet.md"]:
        ref = kb / name
        if ref.is_file():
            chapters[name] = ref.read_text(encoding="utf-8")

    return chapters


def build_system_prompt() -> str:
    skill = _load_skill_md()
    chapters = _load_knowledge_base(KNOWLEDGE_BASE_PATH)

    if chapters:
        kb_section = "\n\n---\n\n## 知识库内容（已内联）\n\n"
        kb_section += "以下章节摘要已经直接提供给你，不需要再读取文件：\n\n"
        for name, content in chapters.items():
            kb_section += f"### {name}\n\n{content}\n\n"
        return skill + kb_section
    else:
        note = (
            "\n\n---\n\n"
            "## 注意\n\n"
            "当前为 API 模式，无法读取本地知识库文件。"
            "请基于你的训练数据中关于《交互设计语言 (IxDL)》的知识来回答问题。"
            "如果某个细节不确定，请诚实说明，不要编造。"
        )
        return skill + note


# ── 初始化 ────────────────────────────────────────────────────

SYSTEM_PROMPT = build_system_prompt()

client = OpenAI(api_key=API_KEY, base_url=API_BASE)


# ── 请求/响应模型 ─────────────────────────────────────────────

class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        description="用户的交互设计问题",
        examples=["什么是缓冲式越界切换？", "捏合缩放和双击缩放各有什么优劣？"],
    )
    model: Optional[str] = Field(
        "",
        description="覆盖默认模型，如 deepseek-reasoner",
        examples=[None, "deepseek-reasoner"],
    )
    max_tokens: int = Field(default=4096, ge=1, le=65536)
    stream: bool = Field(default=False, description="是否流式返回")


class ChatResponse(BaseModel):
    answer: str
    model: str
    usage: dict


# ── FastAPI 应用 ──────────────────────────────────────────────

app = FastAPI(
    title="IxDL Agent Answer",
    description="基于《交互设计语言》的结构化交互设计问答 API。",
    version="1.0.0",
    servers=[{"url": "http://47.112.202.42:8000", "description": "IxDL API server"}],
)


@app.on_event("startup")
async def startup():
    if not API_KEY:
        raise RuntimeError("DEEPSEEK_API_KEY 未设置")


@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL}


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    """非流式问答。"""
    try:
        response = client.chat.completions.create(
            model=req.model or MODEL,
            max_tokens=req.max_tokens,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": req.question},
            ],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    choice = response.choices[0]
    return ChatResponse(
        answer=choice.message.content or "",
        model=response.model,
        usage={
            "input_tokens": response.usage.prompt_tokens if response.usage else 0,
            "output_tokens": response.usage.completion_tokens if response.usage else 0,
        },
    )


@app.post("/chat/stream")
async def chat_stream(req: ChatRequest):
    """流式问答（SSE）。"""

    async def event_stream() -> AsyncGenerator[str, None]:
        try:
            stream = client.chat.completions.create(
                model=req.model or MODEL,
                max_tokens=req.max_tokens,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": req.question},
                ],
                stream=True,
            )
            for chunk in stream:
                delta = chunk.choices[0].delta
                if delta.content:
                    yield f"data: {delta.content}\n\n"
            yield "data: [DONE]\n\n"
        except Exception as e:
            yield f"data: [ERROR] {e}\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={"X-Model": req.model or MODEL},
    )
