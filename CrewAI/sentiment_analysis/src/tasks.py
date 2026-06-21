from crewai import Task


def create_search_task(agent, topic: str):
    return Task(
        description=f"搜索关于 '{topic}' 的最新新闻，返回5条最相关的结果。",
        expected_output="5条新闻的标题、来源和摘要。",
        agent=agent
    )


def create_analyze_task(agent, search_results: str):
    return Task(
        description=f"""
        请对以下搜索结果逐一进行情感倾向分析：

        {search_results}

        每条新闻请输出：【情感倾向】正面/负面/中性 【理由】简短说明
        """,
        expected_output="每条新闻的情感倾向分析结果。",
        agent=agent
    )


def create_report_task(agent, topic: str, analyze_results: str):
    return Task(
        description=f"""
        请基于以下舆情分析结果，生成一份舆情报告。

        话题：{topic}

        分析结果：
        {analyze_results}

        报告要求：
        1. 整体情感倾向总结
        2. 主要话题和关键词
        3. 风险点提示（如有）
        4. 建议和应对措施
        """,
        expected_output="一份结构完整的舆情报告，包含总结、分析、建议三大部分。",
        agent=agent
    )