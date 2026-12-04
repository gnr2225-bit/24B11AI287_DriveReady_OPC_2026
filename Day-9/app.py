import logging, uuid
from langgraph.types import Command
from langgraph.errors import GraphRecursionError
from tools import llm
from team import graph

def main():
    logging.basicConfig(level=logging.INFO,format='%(asctime)s %(message)s',handlers=[logging.FileHandler('team.log',encoding='utf-8'),logging.StreamHandler()])
    if llm is None: print('Set GROQ_API_KEY in .env first.'); return
    print('Sweet Crumbs | Owner: for marketing | quit to exit')
    while True:
        msg=input('> ').strip()
        if msg.lower()=='quit': break
        if not msg: continue
        config={'configurable':{'thread_id':str(uuid.uuid4())},'recursion_limit':15}
        try:
            result=graph.invoke({'message':msg,'done':[]},config)
            if result.get('__interrupt__'):
                print('OWNER approval:',result['__interrupt__'][0].value['order'])
                result=graph.invoke(Command(resume=input('yes / no: ')),config)
            print('Bot:',result.get('reply','Please contact the owner.'))
        except GraphRecursionError: print('Bot: Sorry, that took longer than expected. The owner will reply personally.')
        except Exception as e:
            logging.getLogger('team').error('Request failed: %s',type(e).__name__)
            print('Bot: Something went wrong. Please try again.')
if __name__=='__main__': main()
