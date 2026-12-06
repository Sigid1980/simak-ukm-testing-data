import json, urllib.request, urllib.parse, http.cookiejar, sys
B = "http://127.0.0.1:8766/api.php"
class C:
    def __init__(s):
        s.cj = http.cookiejar.CookieJar(); s.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(s.cj)); s.csrf = ''
        s.get('session')
    def _do(s, req):
        try:
            r = s.op.open(req); code = r.status; body = r.read()
        except urllib.error.HTTPError as e:
            code = e.code; body = e.read()
        j = json.loads(body or b'{}')
        if isinstance(j, dict) and 'csrf' in j: s.csrf = j['csrf']
        return code, j
    def get(s, a): return s._do(urllib.request.Request(f"{B}?a={a}"))
    def post(s, a, d, csrf=True):
        data = urllib.parse.urlencode({'a': a, 'd': json.dumps(d)}).encode()
        req = urllib.request.Request(B, data=data, headers={'X-CSRF': s.csrf if csrf else 'salah'})
        return s._do(req)
def login(u, p='Rahasia123'):
    c = C(); code, j = c.post('login', {'username': u, 'password': p}); return c, code, j
def ans(nama='Mhs Satu', jk='Laki-laki', bb=60, tb=1.70, sis=110, dia=70, gds=90, kol=150, lp=78, fr=None):
    return {'p': {'nama': nama, 'tgl': '2026-12-01', 'lahir': '2004-05-01', 'jk': jk, 'hp': '0812000'},
            'u': {'bb': bb, 'tb': tb, 'sis': sis, 'dia': dia, 'gds': gds, 'kol': kol, 'lp': lp}, 'fr': fr or {}, 'kel': {}, 'diri': {}}

R=[]
duta,_,_=login('duta')
data=[('2201001','Andi Pratama','Laki-laki',dict(bb=62,tb=1.72,sis=112,dia=72,gds=95,kol=160,lp=80),{}),
('2201002','Budi Santoso','Laki-laki',dict(bb=88,tb=1.70,sis=150,dia=95,gds=130,kol=210,lp=98),{'rokok':'Ya'}),
('2201003','Citra Lestari','Perempuan',dict(bb=70,tb=1.58,sis=124,dia=78,gds=100,kol=190,lp=84),{}),
('2201004','Dewi Anggraini','Perempuan',dict(bb=55,tb=1.60,sis=118,dia=76,gds=215,kol=170,lp=74),{}),
('2201005','Eko Saputra','Laki-laki',dict(bb=66,tb=1.75,sis=110,dia=70,gds=92,kol=150,lp=79),{})]
for nim,nama,jk,u,fr in data:
    a=ans(nama=nama,jk=jk,**u,fr=fr); a['p']['hp']='08120000'+nim[-3:]
    c,j=duta.post('skrining_save',{'nim':nim,'src':'hardcopy','no':'F-'+nim[-3:],'a':a})
    print(nim,c,j.get('risk'),j.get('error'))
