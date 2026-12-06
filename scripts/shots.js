const { chromium } = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox','--lang=id-ID'], env: {...process.env, LANG: 'id_ID.UTF-8', LANGUAGE: 'id'} });
  const login = async (u) => {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2, locale: 'id-ID', timezoneId: 'Asia/Jakarta' });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8766/');
    await p.fill('input[name=username]', u); await p.fill('input[name=password]', 'Rahasia123');
    await p.press('input[name=password]', 'Enter');
    await p.waitForSelector('.sk-nav'); await p.waitForTimeout(500);
    return p;
  };
  let p = await login('duta');
  await p.click('nav.sk-nav button:has-text("Input hardcopy")'); await p.waitForTimeout(600);
  await p.screenshot({ path: '/tmp/shots/duta-input-0.png', fullPage: true });
  await p.click('button:has-text("Mulai salin formulir")'); await p.waitForTimeout(700);
  const f = async (sel, v) => { try { await p.fill(sel, v, {timeout: 800}); } catch (e) {} };
  console.log(await p.evaluate(() => [...document.querySelectorAll('main input, main select, main textarea')].map(e => e.name + ':' + e.type).join(' ')));
  await f('[name=no_kertas]','F-006'); await f('[name=p_urut]','6'); await f('[name=p_tgl]','2026-12-01'); await f('[name=p_ktp]','3400000000000006');
  await f('[name=p_lahir]','2004-03-12'); await f('[name=p_alamat]','Jl. Contoh No. 6'); await f('[name=p_kerja]','Mahasiswa'); await f('[name=p_hp]','0812000006');
  try { await p.selectOption('[name=p_jk]', {index: 2}); } catch (e) {}
  for (const [k,v] of [['u_bb','58'],['u_tb','160'],['u_sis','116'],['u_dia','74'],['u_gds','98'],['u_kol','165'],['u_lp','76']]) await f(`[name=${k}]`, v);
  await p.screenshot({ path: '/tmp/shots/duta-form.png', fullPage: true });
  p = await login('pkm'); await p.waitForTimeout(5000); await p.addStyleTag({content: '.toast,[class*=toast]{display:none!important}'});
  await p.screenshot({ path: '/tmp/shots/pkm-0.png', fullPage: true });
  console.log('----'); console.log(await p.locator('main').innerText().then(t => t.slice(0, 1200)));
  await b.close();
})();
