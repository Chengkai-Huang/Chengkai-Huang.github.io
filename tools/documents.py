"""Optional PDF rebuild. Requires Python 3, reportlab and Inkscape (for the illustration)."""
from pathlib import Path
import subprocess
import tempfile
import json
from html import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

site=Path(__file__).resolve().parents[1]
dest=site/'assets/files'
papers=json.loads((site/'tools/publications.json').read_text(encoding='utf-8'))
name='Chengkai Huang'
mail='chengkay.huang@gmail.com'
url='https://chengkai-huang.github.io/'
school='Beijing Normal-Hong Kong Baptist University'
prospectus='https://gs.bnbu.edu.cn/info/1021/2975.htm'
for face, filename in [('Regular','DMSans_400Regular'),('Bold','DMSans_700Bold'),('Display','Lora_400Regular')]:
    pdfmetrics.registerFont(TTFont(face,str(site/f'assets/fonts/{filename}.ttf')))
pdfmetrics.registerFontFamily('Regular',normal='Regular',bold='Bold',italic='Regular',boldItalic='Bold')
W,H=A4
x=40
w=W-2*x
ink='#132F45'
blue='#11537B'
muted='#456171'
accent='#C84826'
line='#CBDCE2'
body='#293F50'
paper='#FCFBF8'
def new(filename,title):
    global c
    c=Canvas(str(dest/filename),pagesize=A4,pageCompression=1)
    c.setTitle(title)
    c.setAuthor(name)
    c.setCreator(name)
def box(left,y,width,height,clr,r=0):
    c.setFillColor(HexColor(clr))
    c.roundRect(left,H-y-height,width,height,r,stroke=0,fill=1)
def label(s,y,left=x,size=11,face='Regular',clr=body,right=False,link=None):
    t=pdfmetrics.stringWidth(s,face,size)
    left=left-t if right else left
    assert left>=0 and left+t<W-21,(s,left+t)
    c.setFont(face,size)
    c.setFillColor(HexColor(clr))
    c.drawString(left,H-y,s)
    if link:c.linkURL(link,(left,H-y-3,left+t,H-y+size+1),relative=0,thickness=0)
def par(s,y,left=x,width=w,size=10.7,lead=14.2,face='Regular',clr=body,draw=True):
    sty=ParagraphStyle('p',fontName=face,fontSize=size,leading=lead,textColor=HexColor(clr),splitLongWords=0,spaceBefore=0,spaceAfter=0)
    p=Paragraph(s,sty)
    _,h=p.wrap(width,900)
    if draw:p.drawOn(c,left,H-y-h)
    return y+h
def title(s,y):
    label(s,y,size=17,face='Display',clr=ink)
    box(x,y+8,w,.62,line)
    return y+20
def footer(n):
    box(x,H-43,w,.65,line)
    label(name,H-26,size=9,face='Bold',clr=blue,link=url)
    label('Curriculum vitae    /    December 2026',H-26,left=x+100,size=9,clr=muted)
    label(f'{n}   /   4',H-26,W-x,9,'Bold',blue,True)
    c.showPage()
def head(s):
    label(name,42,size=12,face='Bold',clr=blue,link=url)
    label('CURRICULUM VITAE',42,W-x,9,'Bold',muted,True)
    label(s,84,size=26,face='Display',clr=ink)
def entry(y,org,when,sub):
    label(org,y,size=11.2,face='Bold',clr=ink)
    label(when,y,W-x,10,'Bold',blue,True)
    label(sub,y+15.2,size=10.2,clr=muted)
def row(y,lead,text):
    assert pdfmetrics.stringWidth(lead,"Bold",10.5) < 112
    label(lead,y,size=10.5,face='Bold',clr=blue)
    return par(text,y-10,x+122,w-122,10.5,14.4)+17
def cv():
    new('CV.pdf',name+' | Curriculum vitae')
    box(x,36,28,2.1,accent)
    label('CURRICULUM VITAE',40,x+38,9.5,'Bold',blue)
    label('December 2026',40,W-x,9.5,'Regular',muted,True)
    label(name,88,size=35,face='Display',clr=ink)
    label(mail,111,size=10.7,face='Bold',clr=blue,link='mailto:'+mail)
    label('chengkai-huang.github.io',111,W-x,10.7,'Bold',blue,True,url)
    y=par('I study how recommender systems and AI agents learn from past behavior and adapt to changing goals. My work spans sequential and generative recommendation, agent memory, language model alignment and multimodal retrieval.',131,size=11.2,lead=15.4)
    y=title('Academic appointments',y+31)+5
    entry(y,'Incoming Assistant Professor in Artificial Intelligence','Feb 2027',school+' (BNBU), Department of Computer Science, Zhuhai')
    entry(y+41,'Postdoctoral Researcher, UNSW Sydney','Aug 2026 – present','School of Computer Science and Engineering, Data Dynamics Lab, with Prof. Lina Yao')
    entry(y+82,'Postdoctoral Researcher, Macquarie University','2026','Intelligent Computing Lab, with Prof. Lina Yao and Prof. Quan Z. Sheng')
    y=title('Education',y+141)+5
    entry(y,'PhD in Computer Science and Engineering','2021 – 2026','University of New South Wales, Sydney. Supervised by Prof. Lina Yao.')
    entry(y+41,'MS in Computer Science and Technology','2019 – 2021','Harbin Institute of Technology, Shenzhen')
    entry(y+82,'BS in Computer Science and Technology','2015 – 2019','Harbin Engineering University, Harbin')
    y=title('Research internships',y+141)+4
    for org,sub in [('Tencent','Research Intern, CDG AMS Team'),('Kuaishou','Algorithm Intern, OneSearch, AI Retrieval Department (2024)'),('Pengcheng Lab','Algorithm Intern, Artificial Intelligence Department (2019–2020)')]:
        y=row(y,org,sub)
    y=title('Selected honors and awards',y+20)+4
    for yr,content in [('2025','Tencent Rhino-Bird Research Fellowship, SIGIR Student Travel Grant, KDD Outstanding Reviewer, DAAD AINeT Fellowship in Natural Language Processing and UNSW Development and Research Training Grant'),('2020','RICOH Scholarship, Harbin Institute of Technology–RICOH Joint Laboratory'),('2019','Outstanding Graduate, Harbin Engineering University. Second prize, CAAI National Youth Artificial Intelligence Innovation Competition.')]:
        y=row(y,yr,content)
    print('Page 1 end',y)
    assert y<800
    footer(1)
    for n,group in enumerate([papers[:13],papers[13:]],2):
        head('Publications and tutorial')
        label('* Equal contribution     † Corresponding author',106,size=9.4,clr=muted)
        label('Online publication list',106,W-x,9.4,'Bold',blue,True,url+'publications.html')
        def item(p,y,fs,draw):
            titletext=escape(p['title'])
            a=escape(p['authors']).replace(name,'<b>Chengkai Huang</b>')
            if draw:
                label(p['venue'],y+10,x,9.45,'Bold',blue)
                label(str(p['year'])+(' · Oral' if p.get('oral') else ''),y+23,x,9,'Regular',muted)
            head=f'<link href="{escape(p["url"])}">{titletext}</link>'
            pos=par(head,y,x+99,w-99,fs,fs*1.21,'Bold',ink,draw)
            pos=par(a,pos+2,x+99,w-99,fs-.98,fs*1.095,'Regular',muted,draw)
            return max(y+26,pos)
        fs=10.35
        available=661
        while True:
            used=sum(item(p,0,fs,False) for p in group)
            gap=(available-used)/(len(group)-1)
            if gap>8:break
            fs-=.1
            if fs<8.9:raise ValueError('Split publications over more pages.')
        gap=min(gap,19)
        y=126
        for i,p in enumerate(group):
            if i>0:box(x,y-gap*.5,w,.5,line)
            y=item(p,y,fs,True)+gap
        print('Page',n,'font',fs,'gap',gap,'end',y-gap)
        assert y-gap<794
        footer(n)
    head('Research, teaching and service')
    y=title('Australian Research Council projects',133)+6
    y=par('I contributed to the following ARC-funded projects at UNSW Sydney and Macquarie University.',y-10,size=10.4)+20
    for grant,s in [
        ('FT250100092','Advancing Steerable LLM-powered Agents for Dynamic Multimodal Interactions. UNSW Sydney.'),
        ('DP230100233','Towards Generalisable and Unbiased Dynamic Recommender Systems. Macquarie University.'),
        ('DP210101723','Robust Preference Inference from Spatial-Temporal Interaction Networks. Macquarie University.'),
        ('LP190100140','Context and Activity Recognition for Personalised Behaviour Recommendation. Macquarie University.')]:
        y=row(y,grant,s)
    y=title('Teaching and mentoring',y+20)+4
    y=row(y,'UNSW Sydney','Course support for Recommender Systems (COMP9727) and Data Analytics for Graphs (COMP9312).')
    y=row(y,'HIT Shenzhen','Teaching assistant for Advanced Programming Language Design, Web Information Retrieval, and Principles and Applications of Databases.')
    y=row(y,'Mentoring','Research mentoring for doctoral, MPhil, master’s and honours students at UNSW Sydney, Macquarie University, Harbin Institute of Technology, Tsinghua University, Zhejiang University and Xidian University.')
    y=title('Academic service',y+22)+4
    y=row(y,'Program\u00a0committee','AAAI (2026–2027), CIKM (2024–2026), ICMR (2026), KDD (2025), and The Web Conference (2025–2026), including the 2026 research and industry tracks.')
    y=row(y,'Conference review','ACL, ACM Multimedia, CIKM, COLING, COLM, CVPR, ECCV, ICLR, ICML, IJCAI, KDD, NeurIPS, RecSys, SIGIR and The Web Conference.')
    y=row(y,'Journal review','ACM TOIS, TSAS, TIST and TORS. IEEE TPAMI, TSE, TKDE and TAI. Information Processing &amp; Management, Computing, and Tsinghua Science and Technology.')
    y=row(y,'Volunteer','Conference host and volunteer, The Web Conference 2025.')
    y=title('Book project',y+22)+4
    y=row(y,'In preparation','Contributing author, <b>Trustworthy Recommender Systems in the Age of Generative AI and Language Agents</b>. Chapter on security and privacy, Now Publishers.')
    print('Page 4 end',y)
    assert y<798
    footer(4)
    c.save()

def flyer():
    new('Research-Opportunities.pdf','Research opportunities at BNBU | Chengkai Huang')
    box(0,0,W,H,paper)
    box(x,45,24,2,accent)
    label('RESEARCH OPPORTUNITIES',49,x+34,10,'Bold',blue)
    label('BNBU    /    ZHUHAI, CHINA',49,W-x,9.3,'Bold',blue,True)
    label('Personalized and',106,size=30,face='Display',clr=ink)
    label('agentic AI',144,size=30,face='Display',clr=ink)
    with tempfile.TemporaryDirectory() as td:
        img=Path(td)/'harbor.png'
        subprocess.run(['inkscape',str(site/'assets/img/zhuhai.svg'),'--export-filename='+str(img),'--export-width=1250','-b',paper,'-y','1'],check=True)
        c.drawImage(str(img),298,H-234,266,266*465/720,mask='auto')
    label(name,182,size=14.2,face='Bold',clr=blue,link=url)
    label('Incoming Assistant Professor',200,size=11,clr=ink)
    label('Department of Computer Science',215,size=11,clr=ink)
    par('I’ll join Beijing Normal-Hong Kong Baptist University (BNBU) in February 2027. I’m looking for students interested in how recommender systems and AI agents can adapt to people as their goals change.',240,size=12,lead=17.5)
    y=title('Questions we could explore',326)+7
    for i,(heading,detail) in enumerate([
        ('Long-term recommendation','How can a model distinguish a temporary interest from a lasting change in taste?'),
        ('Personalized AI agents','When should an agent rely on memory, and when should it ask a follow-up question?'),
        ('Multimodal retrieval','Which parts of an image or document actually help a model answer a question?')]):
        label('0'+str(i+1),y,size=11,face='Bold',clr=accent)
        label(heading,y,x+32,12,'Bold',ink)
        par(detail,y+4,x+32,w-32,10.8,14.5)
        y+=46
    y=title('Who should get in touch?',y+13)+8
    def col(left,t,s):
        label(t,y,left,11.7,'Bold',blue)
        return par(s,y+8,left,(w-26)/2,10.8,15.2)
    one=col(x,'Prospective PhD students','If you’re interested in a PhD in Computer Science and Technology, send your CV, intended start date and a brief account of a project. What question would you like to tackle next?')
    two=col(x+(w+26)/2,'Current BNBU students','Undergraduates and master’s students are welcome. Share your programme, year, weekly availability and a topic you’d like to try. A course project is a good starting point.')
    y=max(one,two)+28
    box(x,y,w,98,'#E6F1F5',8)
    label('Contact Chengkai Huang',y+25,x+18,11,'Bold',ink)
    label(mail,y+49,x+18,15,'Bold',blue,False,'mailto:'+mail)
    label('Please include your name and research topic in the subject line.',y+74,x+18,10.6,'Regular',body)
    y+=123
    label('chengkai-huang.github.io/students.html',y,x,10,'Bold',blue,link=url+'students.html')
    label('BNBU Graduate School',y,W-x,10,'Bold',blue,True,prospectus)
    y=par('PhD applicants must apply through BNBU. Please consult the Graduate School for current requirements, deadlines and funding details. An inquiry does not guarantee admission or funding.',y+12,size=9.7,lead=13.2,clr=muted)
    print('Flyer end',y)
    assert y<827
    c.showPage()
    c.save()

if __name__=='__main__':
    cv()
    flyer()
