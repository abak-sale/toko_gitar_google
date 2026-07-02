from django import forms
from .models import Gitar, Penjualan

class GitarForm(forms.ModelForm):
    class Meta:
        model  = Gitar
        fields = [
            'merk',
            'model_gitar',
            'modal',
            'kondisi',
            'tanggal_beli',
            'catatan'
        ]
        widgets = {
            'tanggal_beli': forms.DateInput(attrs={'type': 'date'}),
            'catatan'     : forms.Textarea(attrs={'rows': 3}),
        }

class PenjualanForm(forms.ModelForm):
    class Meta:
        model  = Penjualan
        fields = [
            'gitar',
            'harga_jual',
            'catatan'
        ]
        widgets = {
            'catatan': forms.Textarea(attrs={'rows': 3}),
        }