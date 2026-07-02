from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Gitar, Penjualan
from .forms import GitarForm, PenjualanForm
from .sheets_service import kirim_penjualan, ambil_laporan

def dashboard(request):
    laporan   = ambil_laporan()
    penjualan = Penjualan.objects.all()[:10]
    stok      = Gitar.objects.filter(terjual=False)

    return render(request, 'toko/dashboard.html', {
        'laporan'   : laporan,
        'penjualan' : penjualan,
        'stok'      : stok,
    })

def daftar_gitar(request):
    gitars = Gitar.objects.all()
    return render(request, 'toko/daftar_gitar.html', {
        'gitars': gitars
    })

def tambah_gitar(request):
    if request.method == 'POST':
        form = GitarForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Gitar berhasil ditambahkan!')
            return redirect('daftar_gitar')
    else:
        form = GitarForm()
    return render(request, 'toko/tambah_gitar.html', {'form': form})

def catat_penjualan(request):
    if request.method == 'POST':
        form = PenjualanForm(request.POST)
        if form.is_valid():
            penjualan = form.save()

            # Update status gitar jadi terjual
            penjualan.gitar.terjual = True
            penjualan.gitar.save()

            # Kirim ke Google Sheets
            sukses, pesan = kirim_penjualan(penjualan)
            if sukses:
                messages.success(request, f'✅ {pesan}')
            else:
                messages.error(request, f'❌ {pesan}')

            return redirect('dashboard')
    else:
        form = PenjualanForm()
        form.fields['gitar'].queryset = Gitar.objects.filter(terjual=False)

    return render(request, 'toko/catat_penjualan.html', {'form': form})