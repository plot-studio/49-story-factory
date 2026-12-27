"""Счёт сценария. Запуск: python -X utf8 schet.py scenarij.md [--yazyk ru|en|fr] [--temp N] [--posev "рук,шнур"] [--nazvanie "..."]
Формат: ### глава; ИМЯ: реплика или ИМЯ (пометка): реплика; *строка курсивом* — картинка или *Звук: …*; остальное — рассказчик.
Пороги живут только здесь."""
import argparse,re,statistics as st
P={'ru':dict(t=165,ob=(2850,3450),sr=(7,11),kor=25,
     ch=r'\b(груст|печаль|счастлив|зол\b|зла\b|злится|злой|в гневе|растроган|люблю|любит тебя|обиде|обидн|бесит|стыдно|страшно\b|одиноко|тоскливо)'),
   'en':dict(t=205,ob=(3500,4300),sr=(8,12),kor=18,ch=r'\b(sad|sadly|angry|furious|happy|heartbroken|lonely|ashamed|i love you|loves you)\b'),
   'fr':dict(t=215,ob=(3600,4500),sr=(8,12),kor=15,ch=r"\b(triste|en colère|heureux|ému|je t'aime)\b")}
TY=r"(ты|тебя|тебе|тобой|тво[йяёеи]\w*|у тебя|you|your|tu|t'|ton|ta|tes)\b"
a=argparse.ArgumentParser(); a.add_argument('fajl'); a.add_argument('--yazyk',default='ru',choices=P); a.add_argument('--temp',type=float); a.add_argument('--posev',default=''); a.add_argument('--nazvanie',default='')
a=a.parse_args(); p=P[a.yazyk]; temp=a.temp or p['t']
slova=lambda s:re.findall(r"[^\W_]+(?:[-'’][^\W_]+)*",s)
W=lambda s:len(slova(s))
glavy=re.split(r'\n(?=### )',open(a.fajl,encoding='utf8').read())
glavy=[g for g in glavy if g.startswith('### ')]
if not glavy: raise SystemExit('Нет глав «### »: формат описан в references/5-scenarij.md')
IM=re.compile(r'^([^\W\d_a-zа-яё][^a-zа-яё:()]{1,40})(\([^)]*\))?: ')
CH={'две':2,'три':3,'четыре':4,'пять':5,'шесть':6,'семь':7,'восемь':8,'десять':10}
vsego=rep=kad=ty=0; pauza=0.; F=[]; T=[]; chu=[]; first=None; tab=[]; somn=[]; kur=0
for g in glavy:
    h,b=(g.split('\n',1)+[''])[:2]; n0=vsego; q0=pauza
    for l in filter(None,map(str.strip,b.split('\n'))):
        if re.fullmatch(r'\*.*\*',l):
            kad+=1; T.append((vsego,l))
            m=re.search(r'(\d+|'+'|'.join(CH)+r')\s+секунд',l,re.I)
            if m and re.search(r'тиш|пауз|ни звука|только ветер|silence',l,re.I): pauza+=int(CH.get(m[1].lower(),m[1]) if not m[1].isdigit() else m[1])
            continue
        m=IM.match(l); s=l[m.end():] if m else l; T.append((vsego,l))
        if m:
            rep+=1
            if first is None: first=vsego
        else:
            if re.match(r'^[^.!?]{0,40}\S:\s',l) and l[:1].isupper() and l.split(':')[0].isupper(): somn.append(l)
            if re.search(p['ch'],s,re.I): chu.append(s)
            for x in re.split(r'(?<=[.!?…])\s+',s):
                if W(x): F.append(W(x)); ty+=bool(re.match(TY,x.strip('«— '),re.I))
        vsego+=W(s)
    tab.append((h.strip('# '),n0,vsego-n0,q0,pauza-q0))
sek=lambda n,q=0:n/temp*60+q
mm=lambda s:f'{int(s//60)}:{int(s%60):02d}'
M=sek(vsego,pauza)/60
for h,n0,n,q0,q in tab: print(f'{mm(sek(n0,q0)):>6} {n0/vsego:4.0%}  {sek(n,q):4.0f} с  {h}')
def st_(ok,s): print(('да   ' if ok else 'НЕТ  ')+s)
print(); N=len(F); kor=sum(x<=3 for x in F)/N*100; dl=sum(x>15 for x in F)/N*100; sr=st.mean(F)
vop=sum(len(re.findall(r'\?',s)) for _,s in T if not s.startswith('*'))
st_(p['ob'][0]<=vsego<=p['ob'][1],f'слов {vsego} ≈ {M:.1f} мин при {temp:.0f} в минуту, написанная тишина {pauza:.0f} с; надо {p["ob"][0]}–{p["ob"][1]}')
st_(p['sr'][0]<=sr<=p['sr'][1],f'рассказчик: средняя фраза {sr:.1f}; надо {p["sr"][0]}–{p["sr"][1]}')
st_(kor<=p['kor'],f'рассказчик: фраз до трёх слов {kor:.1f} %; надо до {p["kor"]}')
st_(5<=dl<=16,f'рассказчик: фраз длиннее 15 слов {dl:.1f} %; надо 5–16')
st_(ty/N<=.33,f'рассказчик: фраз, начатых с «ты» и «твой», {ty/N:.0%}; надо до 33 %')
st_(3.5<=rep/M<=8,f'реплик {rep}, {rep/M:.1f} в минуту; надо 3,5–8')
st_(1<=vop/M<=3.5,f'вопросов {vop/M:.1f} в минуту; надо 1–3,5')
st_(first is not None and sek(first)<=15,f'первая реплика на {0 if first is None else sek(first):.0f}-й секунде; надо до 15-й')
st_(not chu,f'названных чувств у рассказчика {len(chu)}'+''.join('\n       · '+c[:110] for c in chu))
dlin=[(h,sek(n,q)) for h,_,n,_,q in tab if sek(n,q)>90]
st_(len(dlin)<=3,f'глав длиннее 90 секунд {len(dlin)}; надо до трёх: перелом, беда, финал'+''.join(f'\n       · {h}, {s:.0f} с' for h,s in dlin))
k=lambda a_,b_:{w.lower()[:6] for n,s in T if a_<=n/vsego<b_ for w in slova(s) if len(w)>4}
print(f'     общих корней у первой и последней трети {len(k(0,1/3)&k(2/3,1.01))}: чем больше, тем плотнее возвраты (у образцов около 150 и 195)')
print(f'     строк с картинкой и звуком {kad}')
for l in somn: print('ВНИМАНИЕ: похоже на реплику, но имя не распознано: '+l[:80])
for k_ in filter(None,map(str.strip,a.posev.split(','))):
    q=[(n,s) for n,s in T if re.search(r'\b'+re.escape(k_),s,re.I)]; print(f'\nпосев «{k_}»: {len(q)}'); [print(f'   {n/vsego:4.0%}  {s[:100]}') for n,s in q]
if a.nazvanie: st_(len(a.nazvanie)<=60,f'название {len(a.nazvanie)} знаков, ориентир до 60; первые 40: «{a.nazvanie[:40]}»')
