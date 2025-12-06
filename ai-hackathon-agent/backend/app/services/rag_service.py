import os
import hashlib
import asyncio
import logging
from typing import Dict, Any, AsyncGenerator
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain.chains import RetrievalQA
from app.core.config import config
from app.services.llm_service import LLMService

logger = logging.getLogger(__name__)

class RAGService:
    def __init__(self):
        self.vector_store = None
        self.llm_service = LLMService()
        self._embeddings = None
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        # Create data directories
        os.makedirs(str(config.DATA_DIR), exist_ok=True)
        os.makedirs(config.CHROMA_PERSIST_PATH, exist_ok=True)
        print("[INFO] RAG Service initialized")
    
    @property
    def embeddings(self):
        if self._embeddings is None:
            import os
            os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
            try:
                self._embeddings = HuggingFaceEmbeddings(
                    model_name=config.EMBEDDING_MODEL,
                    model_kwargs={'device': 'cpu'}
                )
            except Exception as e:
                print(f"Error loading embeddings: {e}")
                from langchain_community.embeddings import FakeEmbeddings
                self._embeddings = FakeEmbeddings(size=384)
                print("Using FakeEmbeddings as fallback")
        return self._embeddings

    async def load_document(self, file_path: str, content: str) -> int:
        """Load document content"""
        try:
            doc = Document(
                page_content=content,
                metadata={
                    "source": file_path,
                    "doc_id": hashlib.md5(content.encode()).hexdigest()[:16]
                }
            )

            chunks = self.text_splitter.split_documents([doc])

            if self.vector_store is None:
                # Create new store
                self.vector_store = await asyncio.to_thread(
                    Chroma.from_documents,
                    documents=chunks,
                    embedding=self.embeddings,
                    persist_directory=config.CHROMA_PERSIST_PATH
                )
            else:
                # Add to existing store (blocking)
                await asyncio.to_thread(self.vector_store.add_documents, chunks)

            # Persist to disk (blocking)
            await asyncio.to_thread(self.vector_store.persist)

            logger.info(f"Document loaded: {file_path}, chunks: {len(chunks)}")
            return len(chunks)
        except Exception as e:
            logger.error(f"Error loading document {file_path}: {e}", exc_info=True)
            raise

    async def query(self, question: str, model_name: str = None) -> Dict[str, Any]:
        """Query the RAG system"""
        try:
            if self.vector_store is None:
                return {
                    "answer": "📁 Please upload documents first! I don't have any data to work with yet.\n\nUse the upload button to add PDFs, text files, or documents.",
                    "sources": [],
                    "model_used": model_name or config.DEFAULT_LLM
                }

            # Get LLM
            llm = self.llm_service.get_llm(model_name)

            # Create QA chain
            qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=self.vector_store.as_retriever(
                    search_kwargs={"k": 3}
                ),
                return_source_documents=True
            )

            # Run query in thread (blocking call)
            result = await asyncio.to_thread(qa_chain.invoke, {"query": question})

            # Format sources
            sources = []
            source_docs = result.get("source_documents", [])
            for doc in source_docs:
                sources.append({
                    "source": doc.metadata.get("source", "Unknown"),
                    "content": doc.page_content[:200] + "..."
                })

            return {
                "answer": result["result"],
                "sources": sources,
                "model_used": model_name or config.DEFAULT_LLM
            }
        except Exception as e:
            logger.error(f"Query error for question '{question}': {e}", exc_info=True)
            return {
                "answer": f"Error processing your question: {str(e)}",
                "sources": [],
                "model_used": model_name or config.DEFAULT_LLM
            }

    async def stream_query(self, question: str, model_name: str = None) -> AsyncGenerator[str, None]:
        """Stream the response"""
        try:
            if self.vector_store is None:
                yield "📁 Please upload documents first!"
                return

            # Get relevant documents (blocking)
            docs = await asyncio.to_thread(
                self.vector_store.similarity_search,
                question,
                k=3
            )

            context = "\n\n".join([doc.page_content for doc in docs])
            prompt = f"""Context from documents:
{context}

Based on the above context, answer this question: {question}

Answer: """

            # Stream response
            async for chunk in self.llm_service.generate_stream(prompt, model_name):
                yield chunk
        except Exception as e:
            logger.error(f"Stream query error for question '{question}': {e}", exc_info=True)
            yield f"Error: {str(e)}"
