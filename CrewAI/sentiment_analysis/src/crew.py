from crewai import Crew
from .agents import create_searcher, create_analyst, create_reporter
from .tasks import create_search_task, create_analyze_task, create_report_task
import os


def run_sentiment_analysis(topic: str):
    """
    执行舆情分析完整流程
    """
    # 1. 创建 Agent
    searcher = create_searcher()
    analyst = create_analyst()
    reporter = create_reporter()

    # 2. 搜索任务
    search_task = create_search_task(searcher, topic)
    search_crew = Crew(agents=[searcher], tasks=[search_task], verbose=True)
    search_result = search_crew.kickoff()
    search_text = search_result.raw if hasattr(search_result, 'raw') else str(search_result)

    # 3. 分析任务
    analyze_task = create_analyze_task(analyst, search_text)
    analyze_crew = Crew(agents=[analyst], tasks=[analyze_task], verbose=True)
    analyze_result = analyze_crew.kickoff()
    analyze_text = analyze_result.raw if hasattr(analyze_result, 'raw') else str(analyze_result)

    # 4. 报告任务
    report_task = create_report_task(reporter, topic, analyze_text)
    report_crew = Crew(agents=[reporter], tasks=[report_task], verbose=True)
    report_result = report_crew.kickoff()
    report_text = report_result.raw if hasattr(report_result, 'raw') else str(report_result)

    return {
        "topic": topic,
        "search_results": search_text,
        "analysis": analyze_text,
        "report": report_text
    }