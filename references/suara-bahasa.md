# Suara, bahasa, dan aksara Sunda

## Dialog
- Indonesia: sesuaikan baku atau santai dengan tokoh.
- Sunda: perhatikan undak usuk (lemes untuk yang dihormati, loma untuk sebaya). Contoh: "Wilujeng enjing" (selamat pagi), "Hatur nuhun" (terima kasih), "Bade ka mana?" (mau ke mana, halus). Tandai kalimat yang kurang yakin agar dicek penutur asli.
- Mandarin: tulis hanzi, pinyin, dan arti.
- Inggris: tentukan aksen bila penting.

Lip-sync dan suara Sunda sering belum akurat di generator. Cadangan: rekam suara penutur asli, lalu pakai alat lip-sync atau tempel saat editing, dengan shot yang tidak menonjolkan mulut.

## Lapisan suara
Dialog, ambience, SFX (tepat pada aksinya), musik (turun saat dialog). Jaga karakter suara tiap tokoh tetap sama.

## Aksara Sunda

### Mengubah teks pengguna
1. Ubah teksnya dengan `python scripts/aksara_sunda.py "teks"`. Bila tidak bisa menjalankan kode, ubah manual mengikuti tabel kode di skrip itu, dan minta hasilnya dicek.
2. Ejaan: é (teh), e pepet, eu. Bila pengguna menulis "e" tanpa tanda, tentukan dari kata Sundanya dan tandai yang ragu.
3. Skrip hanya mengalihaksarakan, tidak menerjemahkan. Teks Indonesia baru diterjemahkan ke Sunda bila diminta.
4. Tampilkan teks Latin dan aksaranya berdampingan. Nama asing dan singkatan perlu disesuaikan bunyinya.

### Menaruh di video
Generator video biasanya merusak tulisan. Jangan minta aksara di dalam prompt: sisakan bidang kosong (papan, gulungan, judul) dan tempel saat editing dengan font Noto Sans Sundanese.
