const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const DICT = fs.existsSync('/tmp/simak-scripts/en_dict.json') ? JSON.parse(fs.readFileSync('/tmp/simak-scripts/en_dict.json','utf8')) : {};
const MODE = process.argv[2] || 'dump';
const translate = (dict) => {
  const keys = Object.keys(dict).sort((a,b)=>b.length-a.length);
  const tr = (s) => { if(!s) return s; const t=s.trim(); if(dict[t]!==undefined) return s.replace(t, dict[t]);
    let o=s; for (const k of keys) if (k.length>3 && o.includes(k)) o=o.split(k).join(dict[k]); return o; };
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; const nodes=[]; while((n=w.nextNode())) nodes.push(n);
  for (const x of nodes) x.nodeValue = tr(x.nodeValue);
  for (const e of document.querySelectorAll('input,textarea')) { if (e.placeholder) e.placeholder = tr(e.placeholder); if (['text','search'].includes(e.type)||e.tagName==='TEXTAREA') { if(dict[e.value.trim()]) e.value=dict[e.value.trim()]; } }
  for (const o of document.querySelectorAll('option')) o.text = tr(o.text);
  document.documentElement.lang='en';
};
const dump = () => { const out=new Set(); const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while((n=w.nextNode())){ const t=n.nodeValue.trim(); if(t) out.add(t);} for (const e of document.querySelectorAll('[placeholder]')) out.add(e.placeholder.trim());
  for (const o of document.querySelectorAll('option')) out.add(o.text.trim()); for (const e of document.querySelectorAll('input')) if(e.value && e.type!=='hidden') out.add('VAL:'+e.value); return [...out]; };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox','--lang=en-GB'] });
  const login = async (u) => {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2, locale: 'en-GB', timezoneId: 'Asia/Jakarta' });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8766/');
    await p.fill('input[name=username]', u); await p.fill('input[name=password]', 'Rahasia123');
    await p.press('input[name=password]', 'Enter');
    await p.waitForSelector('.sk-nav'); await p.waitForTimeout(500);
    return p;
  };
  const all = new Set();
  let p = await login('duta');
  await p.click('nav.sk-nav button:has-text("Input hardcopy")'); await p.waitForTimeout(600);
  await p.click('button:has-text("Mulai salin formulir")'); await p.waitForTimeout(700);
  const f = async (sel, v) => { try { await p.fill(sel, v, {timeout: 800}); } catch (e) {} };
  await f('[name=no_kertas]','F-006'); await f('[name=p_urut]','6'); await f('[name=p_tgl]','2026-12-01'); await f('[name=p_ktp]','3400000000000006');
  await f('[name=p_lahir]','2004-03-12'); await f('[name=p_alamat]','6 Example Street'); await f('[name=p_kerja]','Student'); await f('[name=p_hp]','0812000006');
  try { await p.selectOption('[name=p_jk]', {index: 2}); } catch (e) {}
  for (const [k,v] of [['u_bb','58'],['u_tb','1.60'],['u_sis','116'],['u_dia','74'],['u_gds','98'],['u_kol','165'],['u_lp','76']]) await f(`[name=${k}]`, v);
  await p.addStyleTag({content: '.toast,[class*=toast]{display:none!important}'});
  if (MODE==='dump') (await p.evaluate(dump)).forEach(x=>all.add(x));
  else { await p.evaluate(translate, DICT); await p.waitForTimeout(200); await p.screenshot({ path: '/tmp/se/shots/duta-form.png', fullPage: true }); }
  p = await login('pkm'); await p.waitForTimeout(5000); await p.addStyleTag({content: '.toast,[class*=toast]{display:none!important}'});
  if (MODE==='dump') (await p.evaluate(dump)).forEach(x=>all.add(x));
  else { await p.evaluate(translate, DICT); await p.waitForTimeout(200); await p.screenshot({ path: '/tmp/se/shots/pkm-0.png', fullPage: true }); }
  if (MODE==='dump') fs.writeFileSync('/tmp/se/dump.json', JSON.stringify([...all],null,0));
  await b.close();
})();
