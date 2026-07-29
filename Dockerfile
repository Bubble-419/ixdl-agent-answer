FROM python:3.12-slim

WORKDIR /app

# 安装依赖（利用 Docker 层缓存：先拷贝 requirements，再装包）
COPY api/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 拷贝代码
COPY api/ api/
COPY SKILL.md .

# 可选：知识库目录，如果服务器上有的话挂载进来
# RUN mkdir -p /app/.codex-skills/ixdl-interaction-design

EXPOSE 8000

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
