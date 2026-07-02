from django.db import models

class Gitar(models.Model):
    merk         = models.CharField(max_length=100)
    model_gitar  = models.CharField(max_length=100)
    modal        = models.IntegerField()
    kondisi      = models.CharField(max_length=200)
    tanggal_beli = models.DateField()
    terjual      = models.BooleanField(default=False)
    catatan      = models.TextField(blank=True)

    def __str__(self):
        return f"{self.merk} {self.model_gitar}"

    class Meta:
        ordering = ['-tanggal_beli']


class Penjualan(models.Model):
    gitar           = models.ForeignKey(Gitar, on_delete=models.CASCADE)
    harga_jual      = models.IntegerField()
    tanggal_jual    = models.DateField(auto_now_add=True)
    catatan         = models.TextField(blank=True)
    terkirim_sheets = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.gitar} - Rp {self.harga_jual:,}"

    @property
    def laba(self):
        return self.harga_jual - self.gitar.modal

    class Meta:
        ordering = ['-tanggal_jual']