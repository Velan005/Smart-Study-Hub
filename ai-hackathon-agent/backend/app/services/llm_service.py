import json
import aiohttp
from typing import AsyncGenerator
from langchain_community.llms import Ollama
from app.core.config import config

class LLMService:
    def __init__(self):
        self.models = {
            "mistral": "Mistral 7B",
            "llama2": "Llama 2 7B",
            "tinyllama": "TinyLlama 1.1B",
            "zephyr": "Zephyr 7B"
        }
    
    def get_llm(self, model_name: str = None):
        try:
            if model_name is None:
                model_name = config.DEFAULT_LLM
            if model_name not in self.models:
                model_name = config.DEFAULT_LLM
            
            return Ollama(
                model=model_name,
                base_url=config.OLLAMA_BASE_URL,
                temperature=0.7,
                num_predict=512
            )
        except Exception as e:
            print(f"Error initializing LLM: {e}")
            raise
    
    async def check_ollama(self) -> bool:
        try:
            timeout = aiohttp.ClientTimeout(total=5)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(f"{config.OLLAMA_BASE_URL}/api/tags") as resp:
                    return resp.status == 200
        except aiohttp.ClientError as e:
            print(f"Ollama connection error: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error checking Ollama: {e}")
            return False
    
    async def get_models(self) -> list:
        try:
            timeout = aiohttp.ClientTimeout(total=5)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(f"{config.OLLAMA_BASE_URL}/api/tags") as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return [model["name"] for model in data.get("models", [])]
        except Exception as e:
            print(f"Error getting models: {e}")
        return list(self.models.keys())
    
    async def generate_stream(self, prompt: str, model_name: str = None) -> AsyncGenerator[str, None]:
        model = model_name or config.DEFAULT_LLM
        try:
            timeout = aiohttp.ClientTimeout(total=60)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.post(
                    f"{config.OLLAMA_BASE_URL}/api/generate",
                    json={
                        "model": model,
                        "prompt": prompt,
                        "stream": True,
                        "options": {
                            "temperature": 0.7,
                            "num_predict": 512
                        }
                    }
                ) as resp:
                    if resp.status != 200:
                        yield f"❌ Ollama error: Status {resp.status}"
                        return
                    
                    async for line in resp.content:
                        if line:
                            try:
                                decoded_line = line.decode('utf-8').strip()
                                if decoded_line:
                                    data = json.loads(decoded_line)
                                    if "response" in data:
                                        yield data["response"]
                                    elif "error" in data:
                                        yield f"❌ Error: {data['error']}"
                            except json.JSONDecodeError:
                                continue
                            except Exception as e:
                                yield f"❌ Error: {str(e)}"
        except Exception as e:
            yield f"❌ Connection error: {str(e)}\n\nMake sure Ollama is running at {config.OLLAMA_BASE_URL}"