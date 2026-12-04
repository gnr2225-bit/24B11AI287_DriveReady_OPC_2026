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
def save_order(order):
    path=Path('data/orders.csv'); path.parent.mkdir(exist_ok=True)
    with path.open('a',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=['name','item','qty','date','eggless','total'])
        if f.tell()==0: writer.writeheader()
        writer.writerow(order)
