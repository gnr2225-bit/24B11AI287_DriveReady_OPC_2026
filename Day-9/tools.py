import csv
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
import os
load_dotenv()
MENU = {'plum cake':500,'chocolate cake':600,'cupcake':80}
HOURS = {day:'09:00–18:00' for day in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']}
HOURS['Sunday']='Closed'
FAQS = {'delivery':'Pickup only; delivery is not offered.','eggless':'Eggless cakes are available on request.','pickup':'Pickup date requires owner confirmation.','payment':'Payment terms are confirmed by the owner.','custom':'Custom designs require owner approval.','allergy':'Ask the owner about allergens before ordering.','storage':'Ask the owner for product-specific storage guidance.','cancel':'Contact the owner for cancellations.','discount':'Discounts require owner approval.','hours':'Monday to Saturday, 09:00–18:00; Sunday closed.','menu':'Plum cake, chocolate cake and cupcake.','advance':'Advance orders are subject to owner confirmation.'}
llm = ChatGroq(model=os.getenv('GROQ_MODEL','llama-3.3-70b-versatile'),temperature=0) if os.getenv('GROQ_API_KEY') else None
@tool
def get_price(item:str)->str:
    """Look up a menu item price in INR."""
    return str(MENU.get(item.lower(),'Unknown item'))
@tool
def is_open(day:str)->str:
    """Return opening hours for a weekday."""
    return HOURS.get(day.title(),'Unknown day')
@tool
def search_faq(query:str)->str:
    """Search the bakery FAQ collection."""
    import chromadb
    collection=chromadb.PersistentClient(path='data/chroma').get_or_create_collection('sweet_crumbs_faq')
    collection.upsert(ids=list(FAQS),documents=list(FAQS.values()))
    return '\n'.join(collection.query(query_texts=[query],n_results=3)['documents'][0])
def save_order_csv(order):
    path=Path('data/orders.csv'); path.parent.mkdir(exist_ok=True)
    with path.open('a',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=['name','item','qty','date','eggless','total'])
        if f.tell()==0: writer.writeheader()
        writer.writerow(order)


import logging
import smtplib
import threading
from email.message import EmailMessage
log = logging.getLogger("team")
_storage_lock = threading.Lock()

def save_order(order):
    """Save to Sheets, or use the local CSV if Sheets fails."""
    with _storage_lock:
        try:
            import gspread
            sheet = gspread.service_account(filename="credentials.json").open_by_key(os.environ["SHEET_ID"]).sheet1
            sheet.append_row([order[k] for k in ("name", "item", "qty", "date", "eggless", "total")], value_input_option="RAW")
            log.info("sheets: order saved")
        except Exception:
            log.exception("Sheets failed; saving to CSV instead")
            save_order_csv(order)

def send_email(to, subject, body):
    try:
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = os.environ["GMAIL_ADDRESS"], to, subject
        msg.set_content(body)
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
            server.login(os.environ["GMAIL_ADDRESS"], os.environ["GMAIL_APP_PASSWORD"])
            server.send_message(msg)
        log.info("gmail: invoice sent")
        return True
    except Exception:
        log.exception("Email failed; order remains saved")
        return False
