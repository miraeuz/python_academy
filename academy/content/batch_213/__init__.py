"""Lesson workbooks. Examples have explicit, independently specified answers."""
from html import escape
from textwrap import indent
from importlib import import_module

TASKS = []
def workbook(topic, cases, args, contract, program=False):
    items = []
    def add(key, title, statement, body, *answers, inputs=None):
        samples = cases if inputs is None else inputs
        assert len(samples)==len(answers)>=4, (topic,key)
        header = f'def {key}({args}):'
        if program:
            reads = '\n'.join(f'{name}='+('input()' if name=='s' else 'int(input())') for name in args.split(', '))
            solution = reads+'\n'+body
            tests = [dict(stdin='\n'.join(map(str,values))+'\n',expect=str(answer)+'\n') for values,answer in zip(samples,answers)]
            starter='# Dasturingizni yozing\n'
        else:
            solution = header+'\n'+indent(body,'    ')
            tests = [dict(call=key+'('+', '.join(map(repr,values))+')',expect=repr(answer)) for values,answer in zip(samples,answers)]
            starter=header+'\n    pass\n'
        task=dict(id=f'practice30-{topic}-{key}',topic=topic,collection='practice30',kind='prog' if program else 'func',
                  lv=1+len(items)//10,title=title,prompt=escape(contract+' '+statement),solution=solution,
                  tests=tests,starter=starter,hint=None,files=[])
        if not program:
            task.update(name=key,prompt='<code>'+escape(header[4:-1])+'</code>. '+task['prompt'])
        items.append(task)
        TASKS.append(task)
    return add

for module in ('slices','bits','ranges','lists','methods','comprehensions','tuples','pairs','sorting','unpacking'):
    import_module('.'+module,__name__)
