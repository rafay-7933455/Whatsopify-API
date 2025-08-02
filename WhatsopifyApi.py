# FastAPI app connection
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import requests as re
import math
from APIkey import key
from dbConnect import init_db
from contextlib import asynccontextmanager
from models.message import Message
from models.message_note import MessageNote
from models.chat_note import ChatNote
from services import chat_note_service, message_note_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)

headers = {
    "Authorization": f"Bearer {key}"
}

# GET Request End Points
# Searches
@app.get("/name/{name}")
def get_orders_by_name(name: str, auth:str):  # FIX: function name was duplicate
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])
    orders_by_name = []

    for order in orders:
        for address in order.get("shipmentDetails", {}).get("addresses", []):
            if address.get("name") == name:
                orders_by_name.append(order)
                break

    return JSONResponse(content={"Orders": orders_by_name}, status_code=200)

@app.get("/tracking/{tid}")
def get_orders_by_tracking(tid: str, auth: str):
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])
    orders_by_tracking = []

    for order in orders:
        if order.get("tracking", {}).get("tracking_no") == tid:
            orders_by_tracking.append(order)
            break

    return JSONResponse(content={"Orders": orders_by_tracking}, status_code=200)

@app.get("/phone/{phone}")
def get_orders_by_phone(phone: str, auth: str):
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])
    orders_by_phone = []

    for order in orders:
        for address in order.get("shipmentDetails", {}).get("addresses", []):
            if address.get("phone") == phone:
                orders_by_phone.append(order)
                break

    return JSONResponse(content={"Orders": orders_by_phone}, status_code=200)

# 
@app.get("/price_by_order_id/{oid}")
def get_price_by_orderId(oid: str, auth: str):
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])

    for order in orders:
        if order.get("_id") == oid:
            return JSONResponse(content={"Price": order.get("pricing", {}).get("subTotal")}, status_code=200)

    return JSONResponse(content={"Error 404":"Order Not Found"}, status_code=404)

# 
@app.get("/orders_by_customer_id/{customer_id}")
def get_orders_by_customerId(customer_id: str, auth:str):
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])

    my_orders = []

    for order in orders:
        if order.get("customerId") == customer_id:
            my_orders.append(order)

    if my_orders and (my_orders[0] is None or (isinstance(my_orders[0], float) and math.isnan(my_orders[0]))):
        return JSONResponse(content={"Error 404":"Order Not Found"}, status_code=404)
    else:
        return JSONResponse(content={"Orders": my_orders}, status_code=200)

# 
@app.get("/delivery_status_by_order_id/{order_id}")
def get_delivery_status_by_order_id(order_id: str, auth: str):
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])

    for order in orders:
        if order.get("_id") == order_id:
            return JSONResponse(content={"Delivery Status":order.get("deliveryStatus")}, status_code=200)
    
    return JSONResponse(content={"Error 404":"Order Not Found"}, status_code=404)

# 
@app.get("/delivery_status_by_tracking_id/{tracking_id}")
def get_delivery_status_by_tracking_no(tracking_id: str, auth: str):
    response = re.get(url="https://api1.shopilam.com/api/v1/orders", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"})
    orders = response.json().get("orders", [])

    for order in orders:
        track = order.get("tracking", {})
        if track.get("tracking_no") == tracking_id:
            return JSONResponse(content={"Delivery Status":order.get("deliveryStatus")}, status_code=200)
    
    return JSONResponse(content={"Error 404":"Order Not Found"}, status_code=404)

# PUT Request End Points
def helper(order_id: str):
    orders = re.get("https://api1.shopilam.com/api/v1/orders", headers=headers).json().get("orders", [])
    for order in orders:
        if order_id == order.get("_id", {}):
            return order
    return {"Error":"404 Not Found"}

@app.put("/UpdateDelivery/{order_id}/{dStatus}")
def UpdateDelivery(order_id: str, dStatus: str, auth: str):
    order = helper(order_id)
    order["deliveryStatus"] = dStatus
    response = re.put(url=f"https://api1.shopilam.com/api/v1/orders/{order_id}", headers={"Authorization": f"Bearer {auth}", "Content-Type": "application/json"}, json=order)
    if response.ok:
        return {"message": "Delivery status updated successfully"}
    else:
        return {
            "error": "Failed to update delivery status",
            "details": response.text
        }
    
#Log files
@app.get('/logs/')
def get_logs(auth: str):
    return {"text":"Not Coded yet"}

# Database Part
@app.post("/saveMessage/") # done here
async def saveMessage(msg: Message):
    await msg.create()
    return {"Message":"✔️ Message Created Successfully"}

@app.get("/seeMessages/{msg_id}") # done here
async def seeMessages(msg_id: str):
    message = await Message.find(Message.message_id == msg_id).to_list()
    if message:
        return {"Message":message[0]}
    return {"Error 404":"Message Not Found"}

# message notes
@app.post("/addNoteToMessage/") # modular
async def addNoteToMessage(msg_note: MessageNote):
    Note = await message_note_service.add_message_note(msg_note.message_id, msg_note.message_note[0].text) # 1st in the list is used only
    return {"Note Created": Note}

@app.get("/seeNotesOfMessage/{msg_id}") # modular
def GetNotesOfMessage(msg_id: str):
    note = message_note_service.get_message_notes(msg_id)
    return {"Note": note}

@app.put("/messageNotes/") # modular
def update_message_note_by_id(message_id: str, note_id: str, new_text: str):
    response = message_note_service.edit_message_note_by_id(message_id, note_id, new_text)
    if response:
        return {"Response":"Updated The Note"}
    else:
        return {"Error":"Couldn't Updated The Note"}

@app.delete("/messageNote/") # Modular
def del_message_note_by_id(message_id: str, note_id: str):
    response = message_note_service.delete_message_note_by_id(message_id, note_id)
    if response:
        return {"Success": "Note Deleted"}
    else:
        return {"Error":"Couldn't Delete The Note"}

@app.delete("/messageNoteAll/") # modular
def del_all_message_notes():
    response = message_note_service.delete_all_message_notes()
    return {"Message":f"{response} notes deleted"}

# chat notes
@app.post("/addNoteToChat/") # modular
async def addNoteToChat(chat_note: ChatNote):
    Note = chat_note_service.add_chat_note(chat_note.chat_id, chat_note.chat_note[0].text) # 1st in the list is used only
    return {"Note Created": Note}

@app.get("/seeNoteToChat/{chat_id}")
def GetNoteOfChat(chat_id: str):
    note = chat_note_service.get_chat_notes(chat_id)
    return {"Note": note}

@app.put("chatNotes/") # modular
def update_chat_note_by_id(chat_id: str, note_id: str, new_text: str):
    response = chat_note_service.edit_chat_note_by_id(chat_id, note_id, new_text)
    if response:
        return {"Response":"Updated The Note"}
    else:
        return {"Error":"Couldn't Updated The Note"}
    
@app.delete("/chatNote/") # Modular
def del_chat_note_by_id(chat_id: str, note_id: str):
    response = chat_note_service.delete_chat_note_by_id(chat_id, note_id)
    if response:
        return {"Success": "Note Deleted"}
    else:
        return {"Error":"Couldn't Delete The Note"}

@app.delete("/chatNoteAll/") # modular
def del_all_chat_notes():
    response = chat_note_service.delete_all_chat_notes()
    return {"Message":f"{response} notes deleted"}