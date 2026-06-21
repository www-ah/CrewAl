import os
from src.loader import load_document
from src.splitter import split_text
from src.embedder import Embedder
from src.qa_agent import answer_question


def main():
    # 1. 加载文档
    # 请在此处修改为你的文档路径
    doc_path = "data/documents/sample.txt"
    print(f"📄 加载文档: {doc_path}")
    texts = load_document(doc_path)

    # 2. 分块
    print("✂️ 正在分块...")
    chunks = split_text(texts, chunk_size=500, chunk_overlap=50)
    print(f"共生成 {len(chunks)} 个文本块")

    # 3. 向量化存储
    print("📊 正在向量化...")
    embedder = Embedder()
    embedder.create_collection()
    embedder.add_texts(chunks)

    # 4. 问答循环
    print("\n🔍 知识库已就绪！输入问题开始问答（输入 'quit' 退出）")
    while True:
        question = input("\n❓ 请输入问题: ")
        if question.lower() == 'quit':
            break

        # 检索
        print("🔎 正在检索...")
        context_chunks = embedder.query(question, top_k=3)

        if not context_chunks:
            print("❌ 未找到相关信息")
            continue

        print(f"✅ 检索到 {len(context_chunks)} 个相关片段")

        # 生成回答
        print("💬 生成回答...")
        answer = answer_question(question, context_chunks)
        print(f"\n🤖 回答:\n{answer}")


if __name__ == "__main__":
    main()