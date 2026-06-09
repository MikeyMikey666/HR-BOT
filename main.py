from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="企業人事 OJT 助理後端")

# 定義接收前端訊息的資料格式
class ChatMessage(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"status": "HR OJT RAG Bot API is running"}

# 接收前端 Streamlit 傳過來的對話訊息
@app.post("/api/chat")
async def chat_endpoint(payload: ChatMessage):
    user_input = payload.message
    # 這裡先回傳測試訊息，確認 C 槽前後端管道順暢
    ai_reply = f"【測試回應】成功在 C 槽連線！我收到你的問題了：'{user_input}'。目前 RAG 後端管線建置中！"
    return {"reply": ai_reply}