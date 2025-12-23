import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
print(f"DEBUG: API Key exists: {api_key is not None}") # 确认是否为 True
client=OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)


def analyze_review(text):
    """
    核心业务逻辑：调用ai分析情感 
    """
    #---关键点A：system prompt(规则设定)——
    #我们命令AI必须输出JSON格式，且只允许三种结果。

    system_prompt="""你是一个专业的情感分析助手，你的任务是分析用户输入评论的情感倾向。
    请严格遵守以下规则：
    1。必须返回纯json格式的数据。
    2.json需要包含两个字段：
    -"sentiment":只能是 “正面”，“负面”，“中性”。
    -"reason":用一句话解释为什么做出这个判断。
    3.不要输出任何多余的寒暄或者开场白，直接输出json.
    """

    user_prompt=f"用户评论内容：{text}"
    try:
        response=client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role":"system","content":system_prompt},
                    {"role":"user","content":user_prompt} ],
            stream=False,
            response_format={"type":"json_object"}
        )
            
        #获取内容字符串
        result_str=response.choices[0].message.content
        #————关键点B：将字符串转为python字典————
        #AI吐出的是字符串{“sentiment”：“,,,,”},我们需要把它变成真正的对象
        result_json=json.loads(result_str)
        return result_json
    
    except Exception as e:
        print(f"API调用出错：{e}")
        return None
    


if __name__=="__main__":
    print("===AI情感分析器(输入'q'退出)===")

    while True:
        user_input=input("\n请输入一条评论(例如：这家店味道真不错)：")
        if user_input.lower()=='q':
            print("退出程序。")
            break
        if not user_input.strip():
            print("输入不能为空！")
            continue
        
        print("AI分析中....")
        analysis=analyze_review(user_input)

        if analysis:
            print("------")
            print(f"情感倾向:{analysis['sentiment']}")
            print(f"分析理由:{analysis['reason']}")
            print("-------------------")


       



    
