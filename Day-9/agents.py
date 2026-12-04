import logging
import os
from typing import Literal, Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt
from tools import llm, MENU, get_price, is_open, search_faq, save_order, send_email
log=logging.getLogger('team')
class Order(BaseModel):
    name:str=Field(min_length=1)
    item:Literal['plum cake','chocolate cake','cupcake']
    qty:int=Field(ge=1)
    date:str=Field(min_length=1)
    eggless:bool
class OrderCheck(BaseModel):
    complete:bool
    order:Optional[Order]=None

def sales(state):
    agent=create_agent(model=llm,tools=[get_price,is_open,search_faq],system_prompt='You are Sweet Crumbs Sales & Support. Use tools for facts. Never promise delivery or discounts. Ask for missing name, item, quantity, pickup date and eggless preference. Never save orders. Under 60 words.')
    result=agent.invoke({'messages':[{'role':'user','content':state['message']}]}, {'recursion_limit':15})
    update={'reply':result['messages'][-1].content,'done':state.get('done',[])+['sales']}
    check=llm.with_structured_output(OrderCheck).invoke([('system','Extract an order only when the customer explicitly requests one and supplies name, menu item, quantity, pickup date and eggless preference. Never infer missing values.'),('human',state['message'])])
    if check.complete and check.order:
        o=check.order.model_dump(); o['total']=MENU[o['item']]*o['qty']; update['order']=o
        update['reply']=f"Quote: Rs {o['total']}. Awaiting owner approval."
    log.info('sales: complete_order=%s','order' in update)
    return update

def marketing(state):
    post=llm.invoke([('system','Draft a warm Instagram post under 40 words. Never invent prices or offers. Draft only; owner must approve before posting.'),('human',state['message'])]).content
    log.info('marketing: draft written')
    return {'post':post,'reply':'Draft for owner review: '+post,'done':state.get('done',[])+['marketing']}

def owner_approval(state):
    decision=interrupt({'question':'Approve this order?','order':state['order']})
    approved=str(decision).strip().lower() in ('yes','y'); log.info('owner_approval: approved=%s',approved)
    return {'approved':approved}

def operations(state):
    if state.get('approved') is not True: raise PermissionError('Owner approval required')
    o=state['order']; save_order(o)
    invoice=f"INVOICE · Sweet Crumbs Home Bakery\n{o['name']} · {o['qty']} x {o['item']} · pickup {o['date']}\nEggless: {o['eggless']}\nTotal: Rs {o['total']}"
    send_email(os.getenv('OWNER_EMAIL', ''), 'Sweet Crumbs invoice', invoice)
    log.info('operations: saved and invoiced Rs %s',o['total'])
    return {'invoice':invoice,'reply':'Confirmed!\n'+invoice,'done':state.get('done',[])+['operations']}

def decline(state):
    log.info('decline: owner said no'); return {'reply':'Sorry, we cannot confirm this order right now.'}
