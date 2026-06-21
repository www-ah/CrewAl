# agent_hello.py

# 1. 导入 CrewAI 的核心组件
# Agent: 定义 AI 角色的“大脑”和身份
# Task: 定义要完成的具体工作
# Crew: 组织 Agent 和 Task，让它们开始协作
from crewai import Agent, Task, Crew

# 2. 导入 LLM 类，用于连接和管理大语言模型
from crewai import LLM

# 3. 导入操作系统接口，用于管理环境变量（虽然我们待会儿用更直接的方式）
import os
# agent_hello.py

# ... (上一步的导入代码) ...

# =========================================================
# 配置部分：设置 Agent 的“大脑”
# =========================================================

# TODO: 请将 "sk-你的通义千问-API-Key" 替换为你真实的 DashScope API Key
QWEN_API_KEY = "sk-ws-H.RPIMYYE.4Dr6.MEQCIA-r1S4olMMt7xQFDce2e3SKSRQspqrqsD8029TdSKWfAiBwcyzom27Y7Z6US1VDYTn3jhDdZNqoYX4d8YHrhdWe8Q"

# 创建一个 LLM 对象，它包含了模型、地址和钥匙的所有信息
qwen_llm = LLM(
    model="qwen-plus",  # 使用 qwen-plus 模型，速度与能力均衡
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",  # 通义千问的官方接口地址
    api_key=QWEN_API_KEY,
    temperature=0.7  # 控制创造力，0.7 是比较平衡的数值
)

print("✅ 大模型配置完成！")  # 这行是为了让你看到程序运行到哪一步了
# agent_hello.py

# ... (上一步的配置代码) ...

# =========================================================
# 第一步：定义 Agent (智能角色)
# =========================================================

# 创造一个“诗人” Agent
poet = Agent(
    role="一位浪漫主义诗人",  # 角色
    goal="根据给定的主题，创作一首简短、优美的诗歌",  # 目标
    backstory="""你生活在19世纪的欧洲，热爱自然与月光。
    你擅长用简洁的意象表达深刻的情感。
    你的诗作情感细腻，富有韵律。""",  # 背景故事，这会影响生成风格
    verbose=True,  # verbose=True 会打印出 Agent 的“思考”过程，方便我们理解
    llm=qwen_llm   # 指定这个 Agent 使用我们上面配置好的“大脑”
)

# 创造一个“评论家” Agent
critic = Agent(
    role="一位资深文学评论家",
    goal="对诗歌进行点评，指出优点，并提出建设性的改进意见",
    backstory="""你在一家著名文学杂志工作，眼光独到，言辞犀利但富有建设性。
    你擅长分析诗歌的意象、结构和情感表达。""",
    verbose=True,
    llm=qwen_llm
)

print("✅ 两位 Agent (诗人和评论家) 已就位！")
# agent_hello.py

# ... (上一步的 Agent 定义) ...

# =========================================================
# 第二步：定义 Task (工作任务)
# =========================================================

# 给诗人分配一个创作任务
task_write_poem = Task(
    description="请以'秋日黄昏'为主题，创作一首四行短诗。",  # 清晰的指令
    expected_output="一首完整的、四行的、押韵的短诗。",    # 明确的输出要求
    agent=poet,  # 指定这个任务由诗人 Agent 完成
)

# 给评论家分配一个点评任务
task_review_poem = Task(
    description="""请评论这首诗。分析其优点（如意象、情感、韵律），
    并指出可以改进的地方，给出具体建议。""",
    expected_output="一段包含优点分析与改进建议的专业评论。",
    agent=critic,  # 指定这个任务由评论家 Agent 完成
)

print("✅ 两个 Task (写诗和评诗) 已准备就绪！")
# agent_hello.py

# ... (上一步的 Task 定义) ...

# =========================================================
# 第三步：组建 Crew 并启动
# =========================================================

# 1. 创建 Crew 对象，将我们之前定义的 agents 和 tasks 放进去
my_crew = Crew(
    agents=[poet, critic],          # 所有参与的 Agent
    tasks=[task_write_poem, task_review_poem], # 所有需要完成的任务
    verbose=True,                   # 开启团队协作的详细日志
    process="sequential"            # 设定流程：顺序执行。先完成第一个任务，再执行第二个
)

print("="*30)
print("🚀 Crew 组建完成，开始执行任务...")
print("="*30)

# 2. 启动工作！kickoff() 方法会触发整个流程
result = my_crew.kickoff()

# 3. 打印最终结果
print("\n" + "="*30)
print("📝 最终任务成果：")
print("="*30)
print(result)