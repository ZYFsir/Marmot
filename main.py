import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载 .env 文件（如有）
load_dotenv()

# 从环境变量或者直接写死 API Key (这里以兼容多后端的 OpenAI SDK 为例)
# 如果用的是 DeepSeek, Kimi, 甚至本地 vLLM，改这里的 base_url 和 api_key 即可。
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY", "your-api-key-here"), 
    base_url=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1") 
)

def chat_test():
    print("Agent Initializing...")
    
    # 对话记忆池：Agent 的短期记忆
    messages = [
        {"role": "system", "content": "你是起点签约小说作者，擅长大纲塑造与情节设计.作品智商在线，同时幽默风趣，带有很多梗。埋钩子，搞人设，添爽点都是拿手好戏"}
    ]
    
    # 模拟一次对话
    user_input = "这次的写作关键词： 真实狼人杀 无所拘束的主角 搞笑 暴风雪山庄模式"
    print(f"User: {user_input}")
    
    messages.append({"role": "user", "content": user_input})
    
    # 发送请求
    response = client.chat.completions.create(
        model="minimax/minimax-m2.7", # 根据你的实际厂商调整，例如 "deepseek-chat"
        messages=messages
    )
    
    agent_message = response.choices[0].message.content
    print(f"Agent: {agent_message}")

if __name__ == "__main__":
    chat_test()