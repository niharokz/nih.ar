# Reads the downloads of the resume pages back, and tells which words are lost or stuck together. Run it in the root of the site, after tools/resume.mjs.
# Needs pypdf and python-docx. Only the comma after a few words of the education may differ, and the name, which the page has in its title
import re,sys; from pypdf import PdfReader; import docx
def norm(s): return re.sub(r'\s+',' ',s)
for page,files in (('resume',['resume.pdf']),('resume_enbd',['resume/Nihar_Samantaray_Finacle_Retail_Assets.pdf','resume/Nihar_Samantaray_Finacle_Retail_Assets.docx'])):
    b=open(f'content/note/{page}.md').read().split('---\n',2)[2]; b=re.sub(r'^Download:.*$','',b,flags=re.M); b=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',b)
    want=set(re.findall(r"[A-Za-z0-9@./+,'()-]{2,}",re.sub(r'[*#]','',b)))
    for f in files:
        if f.endswith('pdf'): r=PdfReader('resource/'+f); t=norm(' '.join(p.extract_text() for p in r.pages)); n=len(r.pages); links=sum(len([a for a in (p.get('/Annots') or [])]) for p in r.pages)
        else: d=docx.Document('resource/'+f); t=norm(' '.join(''.join(x.text or '' for x in p._p.iter() if x.tag.endswith('}t')) +' ' for p in d.paragraphs)); n='-'; links='-'
        got=set(re.findall(r"[A-Za-z0-9@./+,'()-]{2,}",t)); print(f,'pages',n,'links',links,'| words of the page not found:',sorted(w for w in want if w not in got)[:12],'| strange words:',sorted(w for w in got if w not in want)[:12])
