# Arma hist.json: mes a mes 2026 (Shopify + pauta). Antes del 27 ago los datos de pauta son
# los que se leyeron de Meta Ads Manager y de la cuenta de Google 831-731-3545 (campañas ARMO).
import json,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
SHOP={ # pedidos, venta total (Shopify, total_sales por mes)
 '2025-01':[24,8247353],'2025-02':[25,8101263],'2025-03':[196,88873300],'2025-04':[45,15283505],'2025-05':[44,14970120],
 '2025-06':[28,8387165],'2025-07':[42,16792157],'2025-08':[37,17329945],'2025-09':[47,23162750],'2025-10':[45,17014495],
 '2025-11':[52,17725515],'2025-12':[67,26318620],
 '2026-01':[41,20450955],'2026-02':[61,24960145],'2026-03':[27,13391875],'2026-04':[41,19125787],'2026-05':[185,70886626],
 '2026-06':[609,230137710],'2026-07':[331,126979800],'2026-08':[377,138989900],'2026-09':[2004,541004325],
 '2026-10':[568,155976300],'2026-11':[901,286952390],'2026-12':[605,179356970]}
SHOP_UNTIL='2026-12-22'
# pauta previa (agencia anterior): gasto y ventas que reporta cada plataforma
PREV={ # mes: {plataforma:[gasto, ventas reportadas]}
 '2026-01':{'META':[4046655,82]},
 '2026-02':{'META':[4157294,0]},
 '2026-03':{'META':[4816688,0]},
 '2026-04':{'META':[4614506,0],'GOOGLE':[1017324,14]},
 '2026-05':{'META':[2010598,59],'GOOGLE':[1896475,100]},
 '2026-06':{'META':[11168115,364],'GOOGLE':[7434520,289]},
 '2026-07':{'META':[4536754,140],'GOOGLE':[7243809,186]},
 '2026-08':{'META':[104659,2]}}  # 1-26 ago
PREV_NOTE={'2026-01':'Meta: seguidores, visitas al perfil y una campaña de ventas',
 '2026-02':'Meta: solo seguidores y visitas al perfil','2026-03':'Meta: solo seguidores y visitas al perfil',
 '2026-04':'Meta: tráfico, seguidores y perfil; Google desde abril','2026-05':'Meta catálogo + Google',
 '2026-06':'Meta catálogo y conversiones + Google (Mundial)','2026-07':'Meta catálogo y conversiones + Google',
 '2026-08':'Agencia anterior hasta el 26; nosotros desde el 27'}
d=json.load(open('data.json'))
ours=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0]))
for r in d:
    m=r[0][:7]; o=ours[m][r[1]]; o[0]+=r[8] or 0
    if r[6]=='VENTAS': o[1]+=r[7] or 0
ads_until=max(r[0] for r in d)
rows=[]
for m in sorted(k for k in SHOP if k.startswith('2026')):
    pl={}
    for p,v in PREV.get(m,{}).items(): pl.setdefault(p,[0,0]); pl[p][0]+=v[0]; pl[p][1]+=v[1]
    for p,v in ours.get(m,{}).items(): pl.setdefault(p,[0,0]); pl[p][0]+=round(v[0]); pl[p][1]+=round(v[1])
    who='antes' if m<'2026-08' else ('cambio' if m=='2026-08' else 'lf10')
    ly=SHOP.get('2025'+m[4:])
    rows.append({'m':m,'who':who,'ord':SHOP[m][0],'sale':SHOP[m][1],'ord25':ly[0] if ly else None,'sale25':ly[1] if ly else None,
                 'pl':pl,'note':PREV_NOTE.get(m,'')})
json.dump({'updated':ads_until,'shop_until':SHOP_UNTIL,'rows':rows},open('hist.json','w'),ensure_ascii=False)
for r in rows: print(r['m'],r['who'],r['ord'],round(r['sale']/1e6,1),r['ord25'],{k:[round(v[0]/1e6,2),v[1]] for k,v in r['pl'].items()})
