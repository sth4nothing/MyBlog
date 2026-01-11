#!/bin/bash

# MyBlog 初始化安装脚本

GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}开始初始化 MyBlog 项目...${NC}"

# 1. 后端初始化
echo -e "${GREEN}[1/2] 正在配置后端...${NC}"
cd backend
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
# 初始化数据库
python seed.py
cd ..

# 2. 前端初始化
echo -e "${GREEN}[2/2] 正在配置前端...${NC}"
cd frontend
npm install
cd ..

echo -e "${BLUE}======================================${NC}"
echo -e "${GREEN}初始化完成！${NC}"
echo -e "现在你可以运行 ${BLUE}./run.sh${NC} 来启动项目了。"
echo -e "${BLUE}======================================${NC}"
