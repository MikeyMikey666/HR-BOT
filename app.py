import streamlit as st
import requests

# 設定網頁標題與圖示
st.set_page_config(page_title="企業內部 OJT 與人事行政助理", page_icon="🤖")
st.title("💼 企業 OJT 與人事行政 AI 助理")

# 初始化聊天紀錄
if "messages" not in st.session_state:
    st.session_state.messages = []

# 渲染過去的對話紀錄（相容舊版寫法）
for message in st.session_state.messages:
    if message["role"] == "user":
        st.info(f"🧑 **你說：** {message['content']}")
    else:
        st.success(f"🤖 **AI 助理：** {message['content']}")

st.write("---")

# 舊版相容的輸入方式：文字輸入框 + 送出按鈕
user_query = st.text_input("請問有什麼人事行政或培訓相關問題？（例如：確診怎麼請假？）", key="input_box")
submit_button = st.button("發送訊息")

# 當使用者點擊按鈕，且輸入框不是空的
if submit_button and user_query:
    # 1. 紀錄並即時顯示使用者的話
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    # 2. 發送請求給 FastAPI 後端大腦
    with st.spinner("思考中..."):
        try:
            # 呼叫後端 8000 端口的 API
            response = requests.post(
                "http://127.0.0.1:8000/api/chat",
                json={"message": user_query}
            )
            if response.status_code == 200:
                reply_text = response.json().get("reply", "無回應")
            else:
                reply_text = "後端伺服器回傳錯誤。"
        except Exception as e:
            reply_text = f"連線失敗，請確認 FastAPI 是否啟動。錯誤: {e}"
        
        # 3. 紀錄助理回應
        st.session_state.messages.append({"role": "assistant", "content": reply_text})
        
        # 4. 強制重新整理網頁以顯示最新對話
        st.experimental_rerun()