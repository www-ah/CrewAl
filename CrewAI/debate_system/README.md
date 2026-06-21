# 🎯 多智能体辩论系统

基于 **CrewAI** 构建的多智能体辩论系统，支持多轮辩论、自定义辩手人设、实时直播式输出。这是一个展示多智能体协作、记忆机制和交互式前端设计的完整项目。

> 📌 **项目状态**：已完成开发，可运行 Demo。适用于 Agent 开发学习、技术展示和面试作品。

---

## ✨ 功能特点

| 功能 | 描述 |
| :--- | :--- |
| **多轮辩论** | 支持 2-6 轮辩论，每轮正反方各发言一次，模拟真实辩论赛规则 |
| **自定义人设** | 每位辩手可独立设定角色性格（如“激进的技术乐观派”、“保守的伦理学家”），影响辩论风格 |
| **记忆机制** | 辩手能“记住”之前的发言，确保论点连贯，避免重复 |
| **实时直播** | 每一轮结束后立即显示，模拟真实辩论场景，带有“思考中...”状态 |
| **自动裁决** | 裁判 Agent 基于完整辩论记录给出最终评判 |
| **结果保存** | 自动保存 JSON 格式的完整辩论记录，便于复盘 |

---

## 🛠️ 技术栈

| 技术 | 用途 |
| :--- | :--- |
| **Python 3.10+** | 核心开发语言 |
| **CrewAI** | 多智能体编排框架（Agent、Task、Crew） |
| **Streamlit** | 前端交互界面 |
| **通义千问 (qwen-plus)** | 大语言模型（LLM），提供推理能力 |
| **python-dotenv** | 环境变量管理 |

---

## 🏗️ 项目结构
debate_system/
├── src/
│ ├── init.py
│ ├── agents.py # Agent 定义（辩手 + 裁判）
│ ├── tasks.py # Task 定义（辩论任务 + 裁决任务）
│ └── crew.py # Crew 编排（多轮流程 + 记忆传递）
├── config/
│ └── .env # API Key 配置（不提交到 Git）
├── data/ # 运行结果（JSON 格式）
├── app.py # Streamlit 前端界面
├── start.bat # Windows 一键启动脚本
├── requirements.txt # 项目依赖
└── README.md # 项目说明

text

---

## 🚀 快速开始

### 1. 环境配置

```bash
# 克隆项目
git clone https://github.com/[你的用户名]/debate_system.git
cd debate_system

# 安装依赖
pip install -r requirements.txt
2. 配置 API Key
在 config/ 目录下创建 .env 文件，填写你的通义千问 API Key：

env
QWEN_API_KEY=sk-你的通义千问API密钥
BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
⚠️ 注意：.env 文件已添加到 .gitignore，请勿上传到 GitHub。

3. 运行
Windows 用户：双击 start.bat，浏览器会自动打开。

其他系统：

bash
streamlit run app.py
4. 使用
在左侧侧边栏输入辩论议题

调整辩论轮数（2-6轮）

为正方和反方的每位辩手设定人设

点击 「开始辩论」

观察辩论直播，查看最终裁决

🧠 核心设计
多轮辩论流程
text
用户设定议题 + 人设
    ↓
第1轮：正方1辩 → 反方1辩
    ↓
第2轮：正方2辩 → 反方2辩（历史记忆传递）
    ↓
...
    ↓
第N轮：正方N辩 → 反方N辩
    ↓
裁判综合裁决
记忆机制
每一轮的发言都被存入 history 列表，传递给下一轮辩手作为上下文，确保辩论的连贯性和深度。

人设驱动
通过为每个辩手设定独特的 persona，动态生成 Agent 的 role、goal 和 backstory，使辩论风格多样化。

🎯 项目亮点
亮点	说明
完整的工程化	代码模块化、环境变量分离、一键启动脚本、结果自动保存
交互式前端	Streamlit 实时展示辩论过程，用户体验友好
可扩展架构	支持增加轮数、自定义人设、替换 LLM
记忆机制	历史上下文传递，确保论点的连续性和逻辑性
生产级封装	支持 .bat 一键启动，可分发为独立应用
📸 界面预览
运行项目后，截取辩论设置和直播界面，放在 screenshots/ 目录下。

参数设置	辩论直播
https://screenshots/settings.png	https://screenshots/debate_live.png
📄 License
MIT License

Copyright (c) 2026 [aheng]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.