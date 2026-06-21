import os
import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv

load_dotenv("config/.env")


class Embedder:
    def __init__(self):
        # 使用通义千问的 text-embedding-v4 模型（通过 OpenAI 兼容接口调用）
        self.embedding_fn = embedding_functions.OpenAIEmbeddingFunction(
            api_key=os.getenv("QWEN_API_KEY"),
            model_name="text-embedding-v4",  # 使用 v4 版本
            api_base=os.getenv("BASE_URL")  # https://dashscope.aliyuncs.com/compatible-mode/v1
        )

        self.client = chromadb.PersistentClient(path="./data/chroma_db")
        self.collection = None
        self.collection_name = "documents"

    def get_or_create_collection(self):
        """获取或创建集合"""
        try:
            self.collection = self.client.get_collection(self.collection_name)
        except:
            self.collection = self.client.create_collection(
                name=self.collection_name,
                embedding_function=self.embedding_fn
            )
        return self.collection

    def reset_collection(self):
        """重置集合，清空所有数据"""
        try:
            self.client.delete_collection(self.collection_name)
        except:
            pass
        self.collection = self.client.create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_fn
        )
        return self.collection

    def add_document(self, doc_name: str, chunks: list):
        """添加一个文档的所有文本块"""
        if not self.collection:
            self.get_or_create_collection()

        ids = [f"{doc_name}_{i}" for i in range(len(chunks))]
        metadatas = [{"doc_name": doc_name} for _ in range(len(chunks))]

        self.collection.add(
            documents=chunks,
            ids=ids,
            metadatas=metadatas
        )
        print(f"✅ 已添加文档：{doc_name}，共 {len(chunks)} 个文本块")
        return len(chunks)

    def get_all_documents(self):
        """获取所有已存储的文档名"""
        if not self.collection:
            self.get_or_create_collection()

        result = self.collection.get(include=['metadatas'])

        if not result or not result['metadatas']:
            return []

        doc_names = set()
        for meta in result['metadatas']:
            if meta and 'doc_name' in meta:
                doc_names.add(meta['doc_name'])
        return list(doc_names)

    def document_exists(self, doc_name: str) -> bool:
        """检查文档是否已存在"""
        docs = self.get_all_documents()
        return doc_name in docs

    def delete_document(self, doc_name: str):
        """删除指定文档的所有文本块"""
        if not self.collection:
            self.get_or_create_collection()

        result = self.collection.get(
            where={"doc_name": doc_name}
        )
        if result and result['ids']:
            self.collection.delete(ids=result['ids'])
            print(f"✅ 已删除文档：{doc_name}")
            return len(result['ids'])
        return 0

    def query(self, question: str, top_k: int = 3):
        """检索最相关的文本块"""
        if not self.collection:
            self.get_or_create_collection()

        results = self.collection.query(
            query_texts=[question],
            n_results=top_k
        )
        return results['documents'][0] if results['documents'] else []