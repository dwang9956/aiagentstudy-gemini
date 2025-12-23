import streamlit as st
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# 1. 页面基础配置 (这行代码必须放在所有 Streamlit 命令之前)
st.set_page_config(
    page_title="AI 情感分析大师",
    page_icon="🤖",
    layout="centered"
)

# 2. 加载环境变量
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

# 3. 定义核心 AI 函数 (和昨天一样的逻辑)
def analyze_review(text):
    if not api_key:
        return {"error": "未找到 API Key，请检查 .env 文件"}
    
    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
    
    system_prompt = """
    你是一个专业的情感分析助手。
    请严格遵守以下输出规则：
    1. 必须返回纯 JSON 格式。
    2. JSON 包含 "sentiment" (正面/负面/中性) 和 "reason" (简短理由)。
    """
    
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"用户评论：{text}"}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": str(e)}

# --- 下面是 UI 界面代码 (Streamlit 的魔法) ---

# 侧边栏
with st.sidebar:
    st.header("关于")
    st.markdown("这是你的第一个 **AI Agent Web 应用**。")
    st.markdown("它使用 **DeepSeek** 模型来分析文本情感。")

# 主标题
st.title("🤖 AI 情感分析实验室")
st.write("请输入一段产品评论，AI 将自动识别其情感倾向。")

# 文本输入框
user_input = st.text_area("在此输入评论内容：", height=100, placeholder="例如：这家的咖啡味道太棒了，但是服务员态度一般。")

# 按钮与交互逻辑
if st.button("开始分析", type="primary"):
    if not user_input.strip():
        st.warning("⚠️ 请先输入一点内容再点按钮哦！")
    else:
        # 显示加载转圈圈 (用户体验很重要)
        with st.spinner("AI 正在大脑飞速运转中..."):
            result = analyze_review(user_input)
        
        # 结果展示区
        if "error" in result:
            st.error(f"出错了：{result['error']}")
        else:
            # 根据情感显示不同颜色
            sentiment = result.get("sentiment", "未知")
            reason = result.get("reason", "无")
            
            st.subheader("分析报告：")
            
            # 使用列布局 (Columns)
            col1, col2 = st.columns([1, 2])
            
            with col1:
                if sentiment == "正面":
                    st.success(f"😊 {sentiment}")
                elif sentiment == "负面":
                    st.error(f"😡 {sentiment}")
                else:
                    st.info(f"😐 {sentiment}")
            
            with col2:
                st.info(f"💡 **理由：** {reason}")

            st.json(result) # 把原始 JSON 数据也展示出来给开发者看