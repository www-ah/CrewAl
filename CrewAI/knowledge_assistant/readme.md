# 📚 知识库问答助手

基于 **RAG（检索增强生成）** 架构的智能问答系统。支持上传 PDF/TXT 文档，通过向量检索与大模型生成，精准回答文档相关内容。可本地部署，支持文档管理，是个人知识库的智能助手。

> 📌 **项目状态**：已完成开发，可运行 Demo。展示了 RAG 技术栈的完整落地，适用于知识管理、文档问答等场景。

---

## ✨ 功能特点

| 功能 | 描述 |
| :--- | :--- |
| **文档管理** | 支持上传、删除、清空文档，所有文件存储在本地 `data/documents/` 目录 |
| **智能检索** | 使用通义千问 `text-embedding-v4` 将文本向量化，通过 Chroma 向量数据库进行语义检索 |
| **精准问答** | 基于检索到的相关片段，由 CrewAI Agent 调用大模型生成准确回答，并展示检索来源 |
| **本地优先** | 向量数据库存储在本地，支持离线运行，保护数据隐私 |
| **实时交互** | 基于 Streamlit 构建可视化界面，上传文档后即可提问，操作直观 |

---

## 🛠️ 技术栈

| 技术 | 用途 |
| :--- | :--- |
| **Python 3.10+** | 核心开发语言 |
| **CrewAI** | Agent 编排框架，用于组织问答流程 |
| **Chroma** | 本地向量数据库，存储和检索文本向量 |
| **通义千问 (qwen-plus)** | 大语言模型（LLM），用于生成最终回答 |
| **通义千问 (text-embedding-v4)** | 嵌入模型，将文本转换为向量 |
| **Streamlit** | 前端交互界面 |
| **PyPDF / LangChain** | 文档加载与文本分块 |

---

## 🏗️ 项目结构
knowledge_assistant/
├── src/
│ ├── loader.py # 文档加载器（支持 PDF / TXT）
│ ├── splitter.py # 文本分块器
│ ├── embedder.py # 向量化与检索模块
│ └── qa_agent.py # 问答 Agent
├── data/
│ ├── documents/ # 存放上传的原始文档（自动同步）
│ └── chroma_db/ # 向量数据库存储目录
├── config/
│ └── .env # API Key 配置（不提交到 Git）
├── app.py # Streamlit 前端界面
├── main.py # 命令行版本入口
├── requirements.txt # 项目依赖
└── README.md # 项目说明

text

---

## 🚀 快速开始

### 1. 环境配置

```bash
# 克隆项目
git clone https://github.com/[你的用户名]/knowledge_assistant.git
cd knowledge_assistant

# 安装依赖
pip install -r requirements.txt
2. 配置 API Key
在 config/ 目录下创建 .env 文件，填写你的通义千问 API Key：

env
QWEN_API_KEY=sk-你的通义千问API密钥
BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
⚠️ 注意：.env 文件已添加到 .gitignore，请勿上传到 GitHub。

3. 运行
Web 界面（推荐）：

bash
streamlit run app.py
命令行版本：

bash
python main.py
📖 使用指南
上传文档：在左侧侧边栏点击「上传新文档」，支持 PDF 和 TXT 格式

自动处理：系统会自动加载、分块、向量化并存储文档

开始提问：在主区域输入问题，系统会：

从向量库中检索最相关的 3 个文本片段

将片段作为上下文，由 Agent 生成回答

同时展示检索到的原文片段，增强可解释性

管理文档：侧边栏可查看所有已上传文档，支持删除单个或清空全部

🧠 核心设计
RAG 工作流程
text
用户上传文档 → 文本分块 → 向量化 → 存入 Chroma
                    ↓
用户提问 → 问题向量化 → 语义检索 → 获取相关片段
                    ↓
            Agent 基于片段生成回答
检索与生成分离
检索：使用通义千问 text-embedding-v4 模型将文本转为 1536 维向量，通过 Chroma 进行相似度检索

生成：使用 CrewAI Agent 调用 qwen-plus 模型，基于检索到的上下文生成准确回答，确保内容可溯源

文档生命周期管理
新增：前端上传 → 同时保存原始文件到 data/documents/ 和向量到 Chroma

删除：前端删除 → 同时删除原始文件和向量数据

同步：启动时自动扫描 data/documents/ 目录，加载新文档到知识库

🎯 项目亮点
亮点	说明
完整 RAG 链路	从文档加载、分块、向量化到检索、生成，全流程实现
工程化设计	代码模块化、环境变量分离、本地数据持久化、文档生命周期管理
可解释性	展示检索到的原文片段，让用户了解回答来源
交互友好	Streamlit 界面支持文档上传、管理、提问一体化操作
灵活部署	支持 Web 界面和命令行两种运行方式
📸 界面预览
运行项目后，截取文档管理和问答界面，放在 screenshots/ 目录下。

文档管理	问答交互
https://screenshots/upload.png	https://screenshots/qa.png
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