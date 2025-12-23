import os
from openai import OpenAI
from dotenv import load_dotenv

# 1. 加载 .env 文件里的环境变量
load_dotenv()

# 2. 从环境变量获取 Key
api_key = os.getenv("DEEPSEEK_API_KEY")
if not api_key:
    raise ValueError("找不到 API Key，请检查 .env 文件！")

# 3. 初始化客户端 (连接到 DeepSeek)
# 注意：base_url 必须填 DeepSeek 的地址，否则默认连 OpenAI 会报错
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

print("正在呼叫 AI Agent...")

# 4. 发送请求
try:
    response = client.chat.completions.create(
        model="deepseek-chat",  # 模型名称
        messages=[
            {"role": "system", "content": "你是一个资深的AI开发专家，说话幽默风趣。"},
            {"role": "user", "content": "Hello World! 我正在开始学习开发 AI Agent，请给我一句鼓励的话！"}
        ],
        stream=False
    )
    
    # 5. 获取并打印结果
    print("-" * 30)
    print("AI 回复：")                             
    print(response.choices[0].message.content)
    print("-" * 30)

except Exception as e:
    print(f"出错了：{e}")