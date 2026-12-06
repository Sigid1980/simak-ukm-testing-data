import json, urllib.request, urllib.parse, http.cookiejar, sys
B = "http://127.0.0.1:8765/api.php"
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
R = []
def tc(no, grp, sk, inp, exp, ok, actual):
    R.append((no, grp, sk, inp, exp, 'Sesuai' if ok else 'Tidak sesuai', actual))
adm, c1, j1 = login('admin'); tc('TC01','Autentikasi','Login dengan username dan password benar','admin / password benar','Masuk, peran administrator', c1==200 and j1['me']['role']=='administrator', f"HTTP {c1}, role {j1.get('me',{}).get('role')}")
_, c2, j2 = login('admin','salah123'); tc('TC02','Autentikasi','Login dengan password salah','admin / password salah','Ditolak dengan pesan kesalahan', c2==401, f"HTTP {c2}: {j2.get('error')}")
x = C(); codes = [x.post('login', {'username':'tidakada','password':'x'})[0] for _ in range(6)]
tc('TC03','Autentikasi','Pembatasan percobaan login gagal','6 kali login gagal berturut-turut','Percobaan ke-6 diblokir 15 menit', codes[-1]==429, f"kode: {codes}")
c, j = adm.post('state_x', {}, csrf=False); tc('TC04','Keamanan','Permintaan POST tanpa token CSRF yang benar','Header X-CSRF salah','Ditolak', c==419, f"HTTP {c}: {j.get('error')}")
c, j = adm.get('skrining_save'); tc('TC05','Keamanan','Perintah ubah data lewat GET','GET a=skrining_save','Ditolak, metode tidak diizinkan', c==405, f"HTTP {c}")
nb, _, _ = login('baru'); c, j = nb.get('state'); tc('TC06','Autentikasi','Akun dengan password awal membuka data','Akun baru belum ganti password','Tidak menerima data skrining apa pun', c==200 and j['mhs']==[], f"jumlah data: {len(j['mhs'])}")
c, j = nb.post('password_change', {'old':'Rahasia123','new':'pendek'}); tc('TC07','Autentikasi','Ganti password dengan password lemah','password baru "pendek"','Ditolak, minimal 8 karakter huruf dan angka', c==400, f"HTTP {c}: {j.get('error')}")
duta, _, _ = login('duta')
c, j = duta.post('skrining_save', {'nim':'2201001','src':'langsung','a':ans()}); tc('TC08','Skrining','Input skrining dengan nilai normal','IMT 20,8; TD 110/70; GDS 90; kolesterol 150','Tersimpan, hasil risiko rendah (hijau)', c==200 and j.get('risk')=='hijau', f"HTTP {c}, risk {j.get('risk')}")
c, j = duta.post('skrining_save', {'nim':'2201002','src':'langsung','a':ans(nama='Mhs Dua', sis=150, dia=95)}); tc('TC09','Skrining','Input skrining dengan tekanan darah tinggi','TD 150/95 mmHg','Hasil perlu dirujuk (merah)', c==200 and j.get('risk')=='merah', f"HTTP {c}, risk {j.get('risk')}")
c, j = duta.post('skrining_save', {'nim':'2201003','src':'langsung','a':ans(nama='Mhs Tiga', bb=76, sis=125, dia=75)}); tc('TC10','Skrining','Input skrining dengan IMT gemuk dan pra-hipertensi','BB 76 kg, TB 1,70 m (IMT 26,3); TD 125/75','Hasil perlu pemantauan (kuning)', c==200 and j.get('risk')=='kuning', f"HTTP {c}, risk {j.get('risk')}")
c, j = duta.post('skrining_save', {'nim':'2201003','src':'langsung','a':ans(nama='Mhs Tiga', gds=210)}); tc('TC11','Skrining','Input skrining dengan gula darah sewaktu tinggi','GDS 210 mg/dl','Hasil perlu dirujuk (merah)', c==200 and j.get('risk')=='merah', f"HTTP {c}, risk {j.get('risk')}")
c, j = duta.post('skrining_save', {'nim':'2201003','src':'langsung','a':ans(nama='Mhs Tiga', fr={'rokok':True})}); tc('TC12','Skrining','Input skrining dengan faktor risiko merokok','Pengukuran normal, merokok = Ya','Hasil perlu pemantauan (kuning)', c==200 and j.get('risk')=='kuning', f"HTTP {c}, risk {j.get('risk')}")
c, j = duta.post('skrining_save', {'nim':'2201003','src':'langsung','a':ans(nama='')}); tc('TC13','Validasi','Simpan skrining tanpa nama','Nama kosong','Ditolak: nama wajib diisi', c==400 and 'Nama' in j.get('error',''), f"HTTP {c}: {j.get('error')}")
c, j = duta.post('skrining_save', {'nim':'2201003','src':'langsung','a':ans(nama='Mhs Tiga', tb=160)}); tc('TC14','Validasi','Tinggi badan diisi dalam sentimeter','TB 160','Ditolak: tinggi badan dalam meter', c==400 and 'meter' in j.get('error',''), f"HTTP {c}: {j.get('error')}")
c, j = duta.post('skrining_save', {'nim':'2201003','src':'langsung','a':ans(nama='Mhs Tiga', sis=400)}); tc('TC15','Validasi','Tekanan darah di luar batas wajar','Sistolik 400','Ditolak: tekanan darah tidak wajar', c==400, f"HTTP {c}: {j.get('error')}")
m1, _, _ = login('mhs1'); c, j = m1.post('skrining_save', {'nim':'2201001','src':'langsung','a':ans()}); tc('TC16','Hak akses','Mahasiswa mencoba menginput skrining','login mahasiswa, simpan skrining','Ditolak (403)', c==403, f"HTTP {c}: {j.get('error')}")
pk, _, _ = login('pkm'); c, j = pk.post('skrining_save', {'nim':'2201001','src':'langsung','a':ans()}); tc('TC17','Hak akses','Puskesmas mencoba menginput skrining','login puskesmas, simpan skrining','Ditolak (403)', c==403, f"HTTP {c}")
d1, _, _ = login('dosen1'); c, j = d1.post('skrining_save', {'nim':'2201001','src':'langsung','a':ans()}); tc('TC18','Hak akses','Dosen menimpa skrining yang diinput petugas lain','dosen1 menyimpan ulang data mahasiswa yang diskrining duta','Ditolak (403)', c==403, f"HTTP {c}: {j.get('error')}")
c, j = m1.get('state'); mine = j['mhs']; tc('TC19','Hak akses','Mahasiswa melihat data skrining','login mhs1','Hanya data miliknya sendiri yang tampil', len(mine)==1 and mine[0]['nim']=='2201001' and mine[0]['hasil'] is not None, f"{len(mine)} data, NIM {[m['nim'] for m in mine]}")
c, j = d1.get('state'); leak = [m for m in j['mhs'] if m['a'] is not None or (m['hasil'] and 'risk' in m['hasil'])]; tc('TC20','Hak akses','Dosen melihat daftar mahasiswa','login dosen1','Hanya status sudah/belum skrining, tanpa jawaban dan hasil', len(j['mhs'])==3 and not leak, f"{len(j['mhs'])} baris, {len(leak)} baris berisi jawaban/hasil")
c, j = pk.get('state'); rows = j['mhs']; tc('TC21','Hak akses','Puskesmas melihat daftar rujukan','login puskesmas','Hanya mahasiswa berstatus merah, tanpa isian formulir lengkap', len(rows)>0 and all(r['hasil']['risk']=='merah' and r['a'] is None for r in rows), f"{len(rows)} baris, NIM {[r['nim'] for r in rows]}, kolom {sorted(rows[0].keys()) if rows else []}")
c, j = duta.get('state'); tc('TC22','Hak akses','Duta AOC melihat data skrining','login duta','Seluruh data dan jawaban tampil', len(j['mhs'])==3 and all(m['a'] for m in j['mhs']), f"{len(j['mhs'])} baris lengkap")
c, j = pk.post('tl_save', {'nim':'2201002','status':'Dijadwalkan','jadwal':'2026-12-10','catatan':'Cek ulang tensi'}); tc('TC23','Rujukan','Puskesmas mencatat tindak lanjut','NIM merah, status Dijadwalkan','Tersimpan', c==200, f"HTTP {c}")
c, j = pk.post('tl_save', {'nim':'2201001','status':'Selesai'}); tc('TC24','Rujukan','Puskesmas mencatat tindak lanjut mahasiswa tidak dirujuk','NIM berstatus hijau','Ditolak: rujukan tidak ditemukan', c==400, f"HTTP {c}: {j.get('error')}")
c, j = m1.post('tl_save', {'nim':'2201002','status':'Selesai'}); tc('TC25','Hak akses','Mahasiswa mencoba mencatat tindak lanjut','login mahasiswa','Ditolak (403)', c==403, f"HTTP {c}")
c, j = duta.post('crud_save', {'t':'users','v':{'username':'xx1','role':'administrator','email':'x@x.id','pw':'Rahasia123'}}); tc('TC26','Hak akses','Non-admin mencoba menambah akun administrator','login duta, tambah user','Ditolak (403)', c==403, f"HTTP {c}")
c, j = adm.post('crud_save', {'t':'users','v':{'username':'pkm2','role':'puskesmas','email':'p2@x.id','fn':'Pkm','pw':'Rahasia123'}}); tc('TC27','Administrasi','Admin menambah akun baru','username pkm2, peran puskesmas','Tersimpan, akun wajib ganti password saat masuk pertama', c==200, f"HTTP {c}")
c, j = duta.post('akt_save', {'jenis':'Skrining PTM','tgl':'2026-12-01','desk':'Skrining kampus','durasi':3,'peserta':3}); aid = j.get('id'); tc('TC28','Aktivitas AOC','Duta mencatat aktivitas skrining','jenis Skrining PTM','Tersimpan berstatus Menunggu', c==200, f"HTTP {c}, {aid}")
c, j = duta.post('akt_verify', {'id':aid,'status':'Terverifikasi'}); tc('TC29','Hak akses','Duta mencoba memverifikasi aktivitasnya sendiri','login duta, verifikasi','Ditolak (403)', c==403, f"HTTP {c}")
c, j = d1.post('akt_verify', {'id':aid,'status':'Perlu diperbaiki','catatan':''}); tc('TC30','Aktivitas AOC','Dosen meminta perbaikan tanpa catatan','status Perlu diperbaiki, catatan kosong','Ditolak: catatan wajib', c==400, f"HTTP {c}: {j.get('error')}")
json.dump(R, open(sys.argv[1],'w'), ensure_ascii=False, indent=1)
print(sum(r[5]=='Sesuai' for r in R), '/', len(R))
for r in R: print(r[0], r[5], '|', r[6])
