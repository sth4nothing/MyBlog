#!/bin/bash

# MyBlog 启动脚本

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}正在启动 MyBlog 项目...${NC}"

# 捕获退出信号，确保关闭所有后台进程
cleanup() {
    echo -e "\n${BLUE}正在停止所有服务...${NC}"
    kill $(jobs -p) 2>/dev/null
    exit
}

trap cleanup SIGINT SIGTERM

# 1. 启动后端
echo -e "${GREEN}[1/2] 正在启动后端 (FastAPI)...${NC}"
cd backend
# 如果存在虚拟环境则激活
if [ -d "venv" ]; then
    source venv/bin/activate
elif [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# 启动 uvicorn
python3 -m uvicorn app.main:app --reload --port 8000 > /dev/null 2>&1 &
BACKEND_PID=$!
cd ..

# 2. 启动前端
echo -e "${GREEN}[2/2] 正在启动前端 (Vite)...${NC}"
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo -e "${BLUE}======================================${NC}"
echo -e "${GREEN}服务已成功启动！${NC}"
echo -e "后端 API 地址: ${BLUE}http://localhost:8000${NC}"
echo -e "前端访问地址: ${BLUE}http://localhost:5173${NC}"
echo -e "${BLUE}======================================${NC}"
echo -e "按 ${GREEN}Ctrl+C${NC} 停止所有服务。"

# 等待后台进程
wait
