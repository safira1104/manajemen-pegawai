from django.db import models

class Pegawai(models.Model):
    JENIS_KELAMIN = [
        ('L', 'Laki-laki'),
        ('P', 'Perempuan'),
    ]
    
    PENDIDIKAN = [
        ('SMA', 'SMA/SMK'),
        ('D3', 'Diploma 3'),
        ('S1', 'Strata 1'),
        ('S2', 'Strata 2'),
    ]

    nama_lengkap = models.CharField(max_length=150)
    jenis_kelamin = models.CharField(max_length=1, choices=JENIS_KELAMIN)
    tanggal_lahir = models.DateField()
    pendidikan_terakhir = models.CharField(max_length=3, choices=PENDIDIKAN)
    jabatan = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_lengkap
    
    @property
    def usia(self):
        # Logika OOP: Method untuk menghitung umur secara dinamis
        from datetime import date
        today = date.today()
        return today.year - self.tanggal_lahir.year - ((today.month, today.day) < (self.tanggal_lahir.month, self.tanggal_lahir.day))