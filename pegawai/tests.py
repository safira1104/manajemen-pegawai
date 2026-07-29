from django.test import TestCase
from .models import Pegawai
from datetime import date

class PegawaiModelTest(TestCase):
    def setUp(self):
        # Setup: Membuat data sampel untuk pengujian
        Pegawai.objects.create(
            nama_lengkap="Andi Pratama",
            jenis_kelamin="L",
            tanggal_lahir=date(1995, 5, 15),
            pendidikan_terakhir="S1",
            jabatan="Software Engineer"
        )

    def test_penyimpanan_data(self):
        # Menguji apakah data berhasil masuk dan terbaca dari database
        pegawai = Pegawai.objects.get(nama_lengkap="Andi Pratama")
        self.assertEqual(pegawai.jabatan, "Software Engineer")

    def test_logika_oop_perhitungan_usia(self):
        # Menguji apakah method perhitungan usia dinamis berjalan akurat
        pegawai = Pegawai.objects.get(nama_lengkap="Andi Pratama")
        tahun_ini = date.today().year
        usia_seharusnya = tahun_ini - 1995
        
        # Menyesuaikan logika jika bulan/hari ini belum melewati tanggal lahir
        if (date.today().month, date.today().day) < (5, 15):
            usia_seharusnya -= 1
            
        self.assertEqual(pegawai.usia, usia_seharusnya)