"""Optional PDF rebuild. Requires Python 3, reportlab only."""
from pathlib import Path
import json
from html import escape
from build import preprints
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
ink='#161F29'
blue='#14548A'
muted='#454E56'
accent='#822A28'
line='#D0D5D9'
body='#20262C'
paper='#FFFFFF'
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
    label(f'{n}   /   5',H-26,W-x,9,'Bold',blue,True)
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
    label('CURRICULUM VITAE',40,x,9.5,'Bold',blue)
    label('December 2026',40,W-x,9.5,'Regular',muted,True)
    label(name,88,size=35,face='Display',clr=ink)
    label(mail,111,size=10.7,face='Bold',clr=blue,link='mailto:'+mail)
    label('chengkai-huang.github.io',111,W-x,10.7,'Bold',blue,True,url)
    y=par('My research focuses on sequential and generative recommendation, particularly the timing of user interactions and the representation of long histories. I also work on memory in language agents and multimodal retrieval.',131,size=11.2,lead=15.4)
    y=title('Academic appointments',y+31)+5
    entry(y,'Incoming Assistant Professor in Artificial Intelligence','Feb 2027',school+' (BNBU), Department of Computer Science, Zhuhai')
    entry(y+41,'Postdoctoral Researcher, UNSW Sydney','Aug 2026 – present','School of Computer Science and Engineering, Data Dynamics Lab, with Prof. Lina Yao')
    entry(y+82,'Postdoctoral Researcher, Macquarie University','2026','Intelligent Computing Lab, with Prof. Lina Yao and Prof. Michael Sheng')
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
    manuscripts=[dict(rec,venue='arXiv',year=rec['arxiv'],url='https://arxiv.org/abs/'+rec['arxiv']) for rec in preprints]
    for n,group in enumerate([papers[:13],papers[13:],manuscripts],2):
        head('Selected preprints' if n==4 else 'Publications and tutorial')
        label('* Equal contribution     † Corresponding author',106,size=9.4,clr=muted)
        label('Online publication list',106,W-x,9.4,'Bold',blue,True,url+'publications.html'+('#preprints' if n==4 else ''))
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
        fs=10.9 if n==4 else 10.35
        available=661
        while True:
            used=sum(item(p,0,fs,False) for p in group)
            gap=(available-used)/(len(group)-1)
            if gap>8:break
            fs-=.1
            if fs<8.9:raise ValueError('Split publications over more pages.')
        gap=min(gap,27 if n==4 else 19)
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
    print('Page 5 end',y)
    assert y<798
    footer(5)
    c.save()

def flyer():
    new('Research-Opportunities.pdf','Research opportunities at BNBU | Chengkai Huang')
    label('Research opportunities at BNBU',72,size=28,face='Display',clr=ink)
    label('Chengkai Huang',105,size=14,face='Bold',clr=ink,link=url)
    label('Incoming Assistant Professor, Department of Computer Science',124,size=11.5)
    label(school+' (BNBU), Zhuhai, China',141,size=11.5)
    label(mail,163,size=11.5,face='Bold',clr=blue,link='mailto:'+mail)
    def paragraph(content,y):
        return par(content,y,size=11.9,lead=17.4)
    y=paragraph('I will join BNBU in February 2027. I am looking for Ph.D. students in recommender systems and information retrieval. I also welcome current BNBU undergraduate and master’s students who would like to work with me on a research project.',184)
    y=title('Research topics',y+39)
    for topic,desc,pid in [
        ('Long user histories.','When we compress a year of clicks into a few tokens, which interests disappear? Compare a monthly summary with a record of recent clicks.','chroniclerec'),
        ('Time in sequential recommendation.','Do gaps between clicks help predict the next item? Compare frequent and occasional users.','chronosid'),
        ('Memory in language agents.','If a user changes their mind about one thing, can an assistant update that preference without forgetting the others?','wmem')]:
        rec=next(p for p in preprints if p['id']==pid)
        label_text={'chroniclerec':'ChronicleRec','chronosid':'ChronoSID','wmem':'WMem'}[pid]
        ref=f'<link color="{blue}" href="https://arxiv.org/abs/{rec["arxiv"]}">{label_text}</link>'
        y=paragraph(f'<b>{topic}</b> {desc} See {ref}.',y)+12
    y=title('Ph.D. applicants',y+20)
    y=paragraph('Please email me your CV, your intended start date and a short note about a problem you would like to study. If you have a paper or code to share, include a link and tell me which part you worked on.',y)
    y=paragraph(f'Apply through the <link color="{blue}" href="https://gs.bnbu.edu.cn/">BNBU Graduate School</link>. The <link color="{blue}" href="{prospectus}">2027 research postgraduate prospectus</link> covers admission requirements, application dates and funding arrangements.',y+10)
    y=title('BNBU undergraduate and master’s students',y+34)
    y=paragraph('Tell me your programme, year of study and weekly availability. If you are new to research, a short description of a course project is a good introduction. I would be interested to hear what you tried and what you found difficult.',y)
    print('Recruitment page end',y)
    assert y<764
    box(x,777,w,.65,line)
    label('chengkai-huang.github.io/students.html',798,x,10.7,'Bold',blue,link=url+'students.html')
    label(mail,798,W-x,10.7,'Regular',blue,True,'mailto:'+mail)
    c.showPage()
    c.save()

if __name__=='__main__':
    cv()
    flyer()
