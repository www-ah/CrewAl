import os
from crewai import Agent, Task, Crew,LLM
from crewai_tools import TavilySearchTool

# 1. 设置 API Key
os.environ["TAVILY_API_KEY"] = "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"

# 2. 初始化工具
tavily_tool = TavilySearchTool()


QWEN_API_KEY = "sk-ws-H.RPIMYYE.4Dr6.MEQCIA-r1S4olMMt7xQFDce2e3SKSRQspqrqsD8029TdSKWfAiBwcyzom27Y7Z6US1VDYTn3jhDdZNqoYX4d8YHrhdWe8Q"
BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
qwen_llm = LLM(
    model="qwen-plus",
    base_url=BASE_URL,
    api_key=QWEN_API_KEY,
    temperature=0.7
)
# 3. 创建能搜索的 Agent
researcher = Agent(
    role='新闻研究员',
    goal='查找关于AI Agent的最新趋势',
    backstory='你是一位科技领域的新闻研究专家。',
    tools=[tavily_tool],  # 把工具交给Agent
    verbose=True,
    llm=qwen_llm
)

# 4. 给Agent一个搜索任务
research_task = Task(
    description='搜索2026年Agentic AI的三大趋势。',
    expected_output='一份包含三个趋势的总结报告。',
    agent=researcher
)

# 5. 组建并执行Crew
crew = Crew(
    agents=[researcher],
    tasks=[research_task],
    verbose=True
)

result = crew.kickoff()
print(result)