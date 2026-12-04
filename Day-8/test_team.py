import uuid
import pytest
from langgraph.types import Command
from langgraph.errors import GraphRecursionError
from team import build_graph

def fake_sales(s):
    result={'reply':'Pickup only','done':s.get('done',[])+['sales']}
    if 'Ravi' in s['message']: result['order']={'name':'Ravi','item':'plum cake','qty':2,'date':'24 Dec','eggless':True,'total':1000}
    return result

def fake_marketing(s): return {'post':'Celebrate Diwali with plum cake!','reply':'Draft','done':['marketing']}
def router(s):
    from team import supervisor
    if not s.get('done') and not s['message'].startswith('Owner:'): return {'next':'sales'}
    return supervisor(s)
def config(limit=15): return {'configurable':{'thread_id':str(uuid.uuid4())},'recursion_limit':limit}
@pytest.mark.parametrize('decision',['yes','no'])
def test_order(tmp_path,monkeypatch,decision):
    monkeypatch.chdir(tmp_path); g=build_graph(router,fake_sales,fake_marketing); c=config()
    r=g.invoke({'message':"I'm Ravi, 2 eggless plum cakes for 24 Dec",'done':[]},c)
    assert r.get('__interrupt__'); assert not (tmp_path/'data/orders.csv').exists()
    r=g.invoke(Command(resume=decision),c)
    assert (tmp_path/'data/orders.csv').exists()==(decision=='yes')
    assert ('invoice' in r)==(decision=='yes')
def test_faq():
    r=build_graph(router,fake_sales,fake_marketing).invoke({'message':'Do you deliver?','done':[]},config()); assert r['reply']=='Pickup only' and not r.get('__interrupt__')
def test_marketing():
    r=build_graph(router,fake_sales,fake_marketing).invoke({'message':'Owner: write a Diwali post','done':[]},config()); assert r['post'] and not r.get('__interrupt__')
def test_loop():
    with pytest.raises(GraphRecursionError): build_graph(lambda s:{'next':'sales'},fake_sales,fake_marketing).invoke({'message':'Ravi order','done':[]},config(6))
