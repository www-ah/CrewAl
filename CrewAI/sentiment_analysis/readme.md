# 📊 智能舆情分析系统

基于 **多智能体协作** 构建的舆情分析系统。输入品牌或事件关键词，系统自动搜索新闻、分析情感倾向、生成舆情报告。

> 📌 **项目状态**：已完成开发，可运行 Demo。展示了多智能体协作、工具调用、情感分析等核心能力，适用于品牌监测、舆情分析等场景。

---

## ✨ 功能特点

| 功能 | 描述 |
| :--- | :--- |
| **自动搜索** | 调用 Tavily API 搜索最新相关新闻 |
| **情感分析** | 使用通义千问对每条新闻进行情感倾向判断（正面/负面/中性） |
| **多智能体协作** | 搜索员 → 分析师 → 报告员，三个 Agent 各司其职，顺序完成工作 |
| **可视化界面** | 基于 Streamlit 构建，输入关键词即可一键分析 |
| **结果导出** | 自动保存 JSON 格式的完整分析结果 |

---

## 🛠️ 技术栈

| 技术 | 用途 |
| :--- | :--- |
| **Python 3.10+** | 核心开发语言 |
| **CrewAI** | 多智能体编排框架（Agent、Task、Crew） |
| **Tavily Search API** | 新闻搜索工具 |
| **通义千问 (qwen-plus)** | 大语言模型（LLM），用于情感分析和报告生成 |
| **Streamlit** | 前端交互界面 |
| **python-dotenv** | 环境变量管理 |

---

## 🏗️ 项目结构
sentiment_analysis/
├── src/
│ ├── init.py
│ ├── tools.py # 自定义工具（情感分析）
│ ├── agents.py # Agent 定义（搜索员、分析师、报告员）
│ ├── tasks.py # Task 定义
│ └── crew.py # Crew 编排（顺序执行）
├── config/
│ └── .env # API Key 配置（不提交到 Git）
├── data/ # 运行结果（JSON 格式）
├── app.py # Streamlit 前端界面
├── main.py # 命令行版本入口
├── start.bat # Windows 一键启动脚本
├── requirements.txt # 项目依赖
└── README.md # 项目说明

text

---

## 🚀 快速开始

### 1. 环境配置

```bash
# 克隆项目
git clone https://github.com/[你的用户名]/sentiment_analysis.git
cd sentiment_analysis

# 安装依赖
pip install -r requirements.txt
2. 配置 API Key
在 config/ 目录下创建 .env 文件，填写你的 API Key：

env
QWEN_API_KEY=你的通义千问API密钥
BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
TAVILY_API_KEY=你的Tavily-API密钥
⚠️ 注意：.env 文件已添加到 .gitignore，请勿上传到 GitHub。

3. 运行
Web 界面（推荐）：

bash
streamlit run app.py
命令行版本：

bash
python main.py
Windows 一键启动：
双击 start.bat

📖 使用指南
输入关键词：在左侧边栏输入你想要分析的话题、品牌或事件

开始分析：点击「开始分析」按钮

系统自动执行：

🔍 搜索员 Agent 搜索相关新闻

📝 分析师 Agent 逐条进行情感分析

📄 报告员 Agent 生成完整的舆情报告

查看结果：报告直接显示在主区域，同时自动保存到 data/ 目录

💡 示例关键词
特斯拉、苹果、华为

AI安全、数据隐私、可再生能源

ChatGPT、自动驾驶、量子计算

🧠 核心设计
多智能体协作流程
text
用户输入关键词
    ↓
搜索员 Agent（调用 Tavily API）
    ↓
分析师 Agent（使用情感分析工具）
    ↓
报告员 Agent（生成舆情报告）
    ↓
输出结果（控制台 + JSON 文件）
工具调用机制
搜索工具：TavilySearchTool 封装了 Tavily API 调用

情感分析工具：使用 @tool 装饰器自定义，调用通义千问进行情感判断

工具与 Agent 解耦：工具作为 Agent 的「能力」注入，Agent 自主决定调用时机

情感分析设计
每条新闻经过情感分析工具后，输出格式为：

text
【情感倾向】正面/负面/中性
【理由】一句话说明判断依据
🎯 项目亮点
亮点	说明
多智能体协作	三个 Agent 顺序执行，分工明确，模拟真实工作流
工具调用	结合外部搜索工具和自定义分析工具，扩展 Agent 能力
完整工程化	代码模块化、环境变量分离、一键启动、结果自动保存
交互友好	Streamlit 界面 + 命令行双版本，满足不同使用习惯
📸 界面预览
运行项目后，截取分析界面和报告展示，放在 screenshots/ 目录下。

参数设置	报告展示
https://screenshots/settings.png	https://screenshots/report.png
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