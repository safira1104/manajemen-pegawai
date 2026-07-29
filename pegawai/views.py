from django.shortcuts import render, redirect, get_object_or_404
from .models import Pegawai
from .forms import PegawaiForm

# 1. READ & DASHBOARD (Menampilkan Data dan Grafik)
def dashboard_pegawai(request):
    pegawai = Pegawai.objects.all()
    
    # Data untuk Grafik Jenis Kelamin
    jml_laki = pegawai.filter(jenis_kelamin='L').count()
    jml_perempuan = pegawai.filter(jenis_kelamin='P').count()
    
    # Data untuk Grafik Pendidikan
    jml_sma = pegawai.filter(pendidikan_terakhir='SMA').count()
    jml_d3 = pegawai.filter(pendidikan_terakhir='D3').count()
    jml_s1 = pegawai.filter(pendidikan_terakhir='S1').count()
    jml_s2 = pegawai.filter(pendidikan_terakhir='S2').count()

    # Data untuk Grafik Usia (Menggunakan property usia dari OOP Model)
    usia_under_30 = sum(1 for p in pegawai if p.usia < 30)
    usia_30_40 = sum(1 for p in pegawai if 30 <= p.usia <= 40)
    usia_over_40 = sum(1 for p in pegawai if p.usia > 40)

    context = {
        'pegawai': pegawai,
        'gender_data': [jml_laki, jml_perempuan],
        'pendidikan_data': [jml_sma, jml_d3, jml_s1, jml_s2],
        'usia_data': [usia_under_30, usia_30_40, usia_over_40]
    }
    return render(request, 'pegawai/dashboard.html', context)

# 2. CREATE (Memasukkan Data Baru)
def tambah_pegawai(request):
    if request.method == 'POST':
        form = PegawaiForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PegawaiForm()
    return render(request, 'pegawai/form.html', {'form': form, 'judul': 'Tambah Pegawai'})

# 3. UPDATE (Mengubah Data)
def edit_pegawai(request, id):
    pegawai = get_object_or_404(Pegawai, id=id)
    if request.method == 'POST':
        form = PegawaiForm(request.POST, instance=pegawai)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PegawaiForm(instance=pegawai)
    return render(request, 'pegawai/form.html', {'form': form, 'judul': 'Edit Pegawai'})

# 4. DELETE (Menghapus Data)
def hapus_pegawai(request, id):
    pegawai = get_object_or_404(Pegawai, id=id)
    pegawai.delete()
    return redirect('dashboard')