# test_memory_basic.py
from crewai import Agent, Task, Crew, LLM
import os

# ===== 1. 配置你的 LLM =====
QWEN_API_KEY = "sk-ws-H.RPIMYYE.4Dr6.MEQCIA-r1S4olMMt7xQFDce2e3SKSRQspqrqsD8029TdSKWfAiBwcyzom27Y7Z6US1VDYTn3jhDdZNqoYX4d8YHrhdWe8Q"
BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
# 创建一个 LLM 对象，它包含了模型、地址和钥匙的所有信息
qwen_llm = LLM(
    model="qwen-plus",  # 使用 qwen-plus 模型，速度与能力均衡
    base_url=BASE_URL,  # 通义千问的官方接口地址
    api_key=QWEN_API_KEY,
    temperature=0.7  # 控制创造力，0.7 是比较平衡的数值
)


# ===== 2. 创建一个简单的 Agent 和 Task =====
agent = Agent(
    role="测试员",
    goal="记住并回答关于数字的问题",
    backstory="你是一个记忆测试助手，擅长记住用户提到的数字。",
    verbose=True,
    llm=qwen_llm
)

task = Task(
    description="请记住数字 42，并在回答中明确提到'我记住了数字42'。",
    expected_output="一句话，包含'我记住了数字42'。",
    agent=agent
)

# ===== 3. 创建 Crew（不开启记忆，用于对比） =====
crew_no_memory = Crew(
    agents=[agent],
    tasks=[task],
    verbose=True,
    memory=False  # 明确关闭记忆
)

print("="*50)
print("🔄 第一次运行：无记忆模式")
print("="*50)
result_no_memory = crew_no_memory.kickoff()
print("输出结果：", result_no_memory)

# ===== 4. 创建 Crew（开启记忆） =====
crew_with_memory = Crew(
    agents=[agent],
    tasks=[task],
    verbose=True,
    memory=True  # 开启记忆
)

print("\n" + "="*50)
print("🧠 第二次运行：有记忆模式")
print("="*50)
result_with_memory = crew_with_memory.kickoff()
print("输出结果：", result_with_memory)