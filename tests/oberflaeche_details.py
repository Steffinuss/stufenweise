"""Kleine Oberflächen-Details:
1. Fachwahl „Mathe/Deutsch“ ist in beiden Fächern mittig (in Deutsch ist die Leiste breiter und linksbündig)
2. Lineal-Aufgaben: Gegenstände haben realistische Längen (Radiergummi 3–6 cm, Schlüssel 4–8 cm, Kreide 5–10 cm …)
3. Karte „Für dich“ auf der Fach-Seite: Zeichen, Titel und „Los geht's“ überlappen nicht (Fehler Stefan 07.12.2026), iPad und Handy"""
import asyncio, re
from playwright.async_api import async_playwright
from common import URL, launch  # noqa: E402

async def main():
    async with async_playwright() as p:
        b = await launch(p); pg = await b.new_page(viewport={'width': 1180, 'height': 820}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        for subj, mode in [('M', 'number'), ('D', 'read')]:
            await pg.evaluate(f"settings.subject='{subj}'; app.mode='{mode}'; render()"); await pg.wait_for_timeout(400)
            off = await pg.evaluate("""[...document.querySelectorAll('#modes .subj button')].map(b=>{const t=document.createRange(); t.selectNodeContents(b); const tr=t.getBoundingClientRect(), br=b.getBoundingClientRect(); return Math.round((tr.left-br.left)-(br.right-tr.right));})""")
            print('Fachwahl', subj, 'Versatz', off)
            if any(abs(x) > 2 for x in off): errs.append(f'Fachwahl {subj} nicht mittig: {off}')
        res = await pg.evaluate("""(()=>{const out={}; for(let i=0;i<400;i++){ const it=pick(G_ITEMS.G1)(); const m=it.label.match(/: (\\S+) (\\d+) cm/); if(m){ (out[m[1]] ??= new Set()).add(+m[2]); } }
            return Object.fromEntries(Object.entries(out).map(([k,v])=>[k,[Math.min(...v),Math.max(...v)]]));})()""")
        print('Längen beim Üben/Test:', res)
        lim = await pg.evaluate("RULER_LEN")
        for k, (lo, hi) in res.items():
            a, z = lim[k]
            if lo < a or hi > z: errs.append(f'{k}: {lo}–{hi} cm außerhalb {a}–{z}')
        # 3. Karte „Für dich“: nichts liegt übereinander, nichts ragt heraus
        FY = """(()=>{const c=document.querySelector('.wz-fy'); if(!c) return 'keine Karte';
          const cr=c.getBoundingClientRect(), r=[...c.children].map(e=>[e.className,e.getBoundingClientRect()]), out=[];
          for(let i=0;i<r.length;i++){ const a=r[i][1]; if(a.right>cr.right+1||a.left<cr.left-1) out.push(r[i][0]+' ragt heraus');
            for(let j=i+1;j<r.length;j++){ const b=r[j][1]; if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1) out.push(r[i][0]+'/'+r[j][0]); } }
          return out.join(', ')||'ok';})()"""
        await pg.evaluate("(()=>{const p={id:'fy',name:'Fy',created:1};data.profiles.push(p);selectProfile(p.id);setCell('fy','M|10|I',{status:'nicht',quelle:'test'});setCell('fy','W|W4',{status:'nicht',quelle:'test'});})()")
        for w, h in [(1180, 820), (390, 844)]:
            await pg.set_viewport_size({'width': w, 'height': h})
            for subj in ['M', 'D']:
                await pg.evaluate(f"app.ctx='practice'; app.mode='home'; app.wz={{step:'area', subj:'{subj}'}}; render()"); await pg.wait_for_timeout(200)
                ov = await pg.evaluate(FY); print('Für dich', w, subj, ov)
                if ov != 'ok' and not (subj == 'D' and ov == 'keine Karte'): errs.append(f'Für dich {w} {subj}: {ov}')
        print('ERR', errs); await b.close()
asyncio.run(main())
