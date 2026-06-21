import os
import json
from datetime import datetime
from src.crew import run_sentiment_analysis


def main():
    print("\n" + "=" * 60)
    print("📊 智能舆情分析系统 (命令行版)")
    print("=" * 60)

    # 输入主题
    topic = input("\n📌 请输入要分析的话题（如：华为、AI安全、特斯拉）: ").strip()
    if not topic:
        print("❌ 话题不能为空")
        return

    print(f"\n🚀 开始分析：{topic}")
    print("-" * 60)

    try:
        # 执行分析
        result = run_sentiment_analysis(topic)

        # ===== 输出结果 =====
        print("\n" + "=" * 60)
        print("📄 舆情报告")
        print("=" * 60)
        print(result['report'])

        # ===== 保存结果到文件 =====
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"data/sentiment_result_{timestamp}.json"

        # 确保 data 目录存在
        os.makedirs("data", exist_ok=True)

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print("\n" + "=" * 60)
        print(f"✅ 分析完成！结果已保存至：{filename}")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ 运行出错：{e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()