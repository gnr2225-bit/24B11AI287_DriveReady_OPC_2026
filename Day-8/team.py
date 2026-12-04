import logging
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from tools import llm
from agents import sales, marketing, owner_approval, operations, decline
log=logging.getLogger('team')
class TeamState(TypedDict,total=False):
    message:str # app writes; supervisor, sales, marketing read
    reply:str # workers write sequentially; app reads
    order:dict # sales writes; approval, operations, supervisor read
    approved:bool # owner_approval writes; supervisor, operations read
    invoice:str # operations writes; app reads
    post:str # marketing writes; owner reads
    done:list # workers append sequentially; supervisor reads
    next:str # supervisor writes; routing edge reads
class Decision(BaseModel):
    next:Literal['marketing','sales','operations','FINISH']
    reason:str

def supervisor(state):
    done=state.get('done',[])
    if 'approved' in state: nxt,why='FINISH','order handled'
    elif 'marketing' in done: nxt,why='FINISH','draft completed'
    elif 'sales' in done: nxt,why=('operations','complete order') if state.get('order') else ('FINISH','customer answered')
    elif state['message'].startswith('Owner:'): nxt,why='marketing','owner request'
    else:
        d=llm.with_structured_output(Decision).invoke([('system','Route customer messages to sales. Choose only sales or FINISH. Give a short generic reason without personal details.'),('human',state['message'])]); nxt=d.next if d.next in ('sales','FINISH') else 'sales'; why='model classification'
    log.info('supervisor -> %s (%s)',nxt,why); return {'next':nxt}

def build_graph(router=supervisor, sales_node=sales, marketing_node=marketing):
    b=StateGraph(TeamState)
    for name,fn in [('supervisor',router),('sales',sales_node),('marketing',marketing_node),('owner_approval',owner_approval),('operations',operations),('decline',decline)]: b.add_node(name,fn)
    b.add_edge(START,'supervisor')
    b.add_conditional_edges('supervisor',lambda s:s['next'],{'sales':'sales','marketing':'marketing','operations':'owner_approval','FINISH':END})
    b.add_conditional_edges('owner_approval',lambda s:'operations' if s['approved'] else 'decline',{'operations':'operations','decline':'decline'})
    for name in ['sales','marketing','operations','decline']: b.add_edge(name,'supervisor')
    return b.compile(checkpointer=InMemorySaver())
graph=build_graph()
