<?php
$src = $argv[1];
file_put_contents("$src/app/config.php", "<?php return ['db_driver'=>'sqlite','db_path'=>'$src/app/storage/simak.sqlite','force_https'=>false,'timezone'=>'Asia/Jakarta'];");
require "$src/app/bootstrap.php"; require "$src/app/schema.php";
foreach (schema_sql('sqlite') as $s) db()->exec($s);
$pw = password_hash('Rahasia123', PASSWORD_DEFAULT);
$users = [['admin','administrator',null,'Admin SIMAk'],['duta','duta_aoc',null,'Duta AOC Contoh'],['dosen1','dosen',null,'Dosen Contoh'],['pkm','puskesmas',null,'Puskesmas Mitra']];
$mhs=[['2201001','Andi Pratama'],['2201002','Budi Santoso'],['2201003','Citra Lestari'],['2201004','Dewi Anggraini'],['2201005','Eko Saputra'],['2201006','Fitri Handayani']];
foreach ($mhs as [$n,$m]) $users[]=['m'.$n,'mahasiswa',$n,$m];
foreach ($users as [$u,$r,$n,$d]) q('INSERT INTO users (username,pass_hash,email,first_name,display_name,role,nim,must_change,created_at) VALUES (?,?,?,?,?,?,?,?,?)',[$u,$pw,"$u@contoh.id",$d,$d,$r,$n,0,date('Y-m-d H:i:s')]);
foreach ($mhs as [$n,$m]) q('INSERT INTO mahasiswa (nim,nama,prodi,updated_at) VALUES (?,?,?,?)',[$n,$m,'Informatika',date('Y-m-d H:i:s')]);
q("INSERT INTO settings (k,v) VALUES ('period_nama','Skrining Semester Ganjil 2026')");
echo "ok\n";
