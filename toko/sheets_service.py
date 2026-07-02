import gspread
from google.oauth2.service_account import Credentials
from django.conf import settings

SCOPES = [
    'https://spreadsheets.google.com/feeds',
    'https://www.googleapis.com/auth/drive',
]

def get_sheets_client():
    """Konek ke Google Sheets"""
    creds = Credentials.from_service_account_file(
        settings.GOOGLE_SHEETS_CREDENTIALS,
        scopes=SCOPES
    )
    return gspread.authorize(creds)

def kirim_penjualan(penjualan):
    """Kirim data penjualan ke Google Sheets"""
    try:
        client = get_sheets_client()
        sheet  = client.open(settings.GOOGLE_SHEETS_NAME)
        ws     = sheet.worksheet('Penjualan')

        row = [
            penjualan.id,
            penjualan.tanggal_jual.strftime('%d/%m/%Y'),
            str(penjualan.gitar),
            penjualan.gitar.merk,
            penjualan.gitar.modal,
            penjualan.harga_jual,
            penjualan.laba,
            penjualan.catatan,
        ]

        ws.append_row(row)

        # Update status terkirim
        penjualan.terkirim_sheets = True
        penjualan.save()

        return True, "Data berhasil dikirim ke Google Sheets!"

    except Exception as e:
        return False, f"Error: {str(e)}"

def ambil_laporan():
    """Ambil data laporan dari Google Sheets"""
    try:
        client = get_sheets_client()
        sheet  = client.open(settings.GOOGLE_SHEETS_NAME)
        ws     = sheet.worksheet('Penjualan')

        data = ws.get_all_records()

        # Hitung statistik — konversi ke int dulu!
        total_penjualan = len(data)
        total_omzet     = sum(int(str(row.get('Harga Jual', 0)).replace('Rp', '').replace('.', '').replace(',', '').strip() or 0) for row in data)
        total_laba      = sum(int(str(row.get('Laba', 0)).replace('Rp', '').replace('.', '').replace(',', '').strip() or 0) for row in data)

        # Gitar paling laku
        merk_count = {}
        for row in data:
            merk = row.get('Merk', '')
            if merk:
                merk_count[merk] = merk_count.get(merk, 0) + 1

        paling_laku = max(merk_count, key=merk_count.get) if merk_count else '-'

        return {
            'total_penjualan' : total_penjualan,
            'total_omzet'     : total_omzet,
            'total_laba'      : total_laba,
            'paling_laku'     : paling_laku,
            'data'            : data,
        }

    except Exception as e:
        return {'error': str(e)}