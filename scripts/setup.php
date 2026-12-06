<?php
$src = $argv[1];
file_put_contents("$src/app/config.php", "<?php return ['db_driver'=>'sqlite','db_path'=>'$src/app/storage/simak.sqlite','force_https'=>false,'timezone'=>'Asia/Jakarta'];");
require "$src/app/bootstrap.php"; require "$src/app/schema.php";
foreach (schema_sql('sqlite') as $s) db()->exec($s);
$pw = password_hash('Rahasia123', PASSWORD_DEFAULT);
$users = [['admin','administrator',null],['duta','duta_aoc',null],['dosen1','dosen',null],['dosen2','dosen',null],['mhs1','mahasiswa','2201001'],['mhs2','mahasiswa','2201002'],['pkm','puskesmas',null],['baru','mahasiswa','2201003']];
foreach ($users as [$u,$r,$n]) q('INSERT INTO users (username,pass_hash,email,first_name,display_name,role,nim,must_change,created_at) VALUES (?,?,?,?,?,?,?,?,?)',[$u,$pw,"$u@x.id",$u,$u,$r,$n,$u==='baru'?1:0,date('Y-m-d H:i:s')]);
foreach ([['2201001','Mhs Satu'],['2201002','Mhs Dua'],['2201003','Mhs Tiga']] as [$n,$m]) q('INSERT INTO mahasiswa (nim,nama,prodi,updated_at) VALUES (?,?,?,?)',[$n,$m,'Informatika',date('Y-m-d H:i:s')]);
q("INSERT INTO settings (k,v) VALUES ('period_nama','Uji')");
echo "ok\n";
