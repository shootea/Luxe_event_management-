from fastapi import FastAPI, Form, Response
from twilio.twiml.messaging_response import MessagingResponse
from app.rag_query import query_rag

app = FastAPI()

@app.post("/whatsapp")
async def whatsapp_webhook(Body: str = Form(...), From: str = Form(...)):
    print(f"📩 Message from {From}: {Body}")

    # Get AI answer
    answer = query_rag(Body)

    # Create Twilio XML reply
    resp = MessagingResponse()
    resp.message(answer)

    print(f"📤 Reply sent: {answer}")

    # Return XML with correct content type
    return Response(content=str(resp), media_type="application/xml")
