from html.parser import HTMLParser
class Sahifa(HTMLParser):
    def __init__(self,html):
        super().__init__()
        self.records=[]
        self.stack=[]
        self.feed(html)
    def handle_starttag(self,tag,attrs):
        i=len(self.records)
        self.records.append([tag,dict(attrs),'',self.stack[:]])
        if tag not in ('img','br','meta','input','hr','link'):
            self.stack.append(i)
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,-1,-1):
            if self.records[self.stack[i]][0]==tag:
                del self.stack[i:]
                break
    def handle_data(self,text):
        for i in self.stack:
            self.records[i][2]+=text

class Locator:
    def __init__(self,page,key,index=None):
        self.page,self.key,self.index=page,key,index
    @property
    def first(self):return self.nth(0)
    def nth(self,i):return Locator(self.page,self.key,i)
    def rows(self):return self.page.data.get(self.key,[])
    def count(self):return len(self.rows())
    def row(self):return self.rows()[self.index]
    def all_text_contents(self):return [r[0] for r in self.rows()]
    def text_content(self):return self.row()[0]
    def get_attribute(self,k):return self.row()[2].get(k)
    def is_visible(self):return bool(self.rows()) and self.row()[1]
    def wait_for(self,state):
        self.page.log.append(('wait',self.key,state))
        if not self.is_visible():raise TimeoutError()
    def click(self):
        self.page.log.append(('click',self.key,self.index))
        if self.key=='#more' and self.page.extra:
            self.page.data.setdefault('.card',[]).append(self.page.extra.pop(0))
    def fill(self,s):self.page.log.append(('fill',self.key,self.index,s))

class Page:
    def __init__(self,data,extra,i):
        self.data,self.extra,self.i=data,extra,i
        self.log=[]
    def locator(self,k):return Locator(self,k)
    def title(self):return ['Kurs','Python','Natija','Sinf','Sinov'][self.i]
    def goto(self,url):
        self.log.append(('goto',url))
        return url
    def go_back(self):self.log.append(('back',))

class PDFPage:
    def __init__(self,text,i):self.text,self.index=text,i
    def extract_text(self):return self.text
class Reader:
    def __init__(self,texts):self.pages=[PDFPage(s,i) for i,s in enumerate(texts)]
class Writer:
    def __init__(self):self.ids=[]
    def add_page(self,page):self.ids.append(page.index)
