import pandas as pd
import os

BOOKS_FILE = 'buku.csv'
MEMBERS_FILE = 'anggota.csv'
TRANSACTIONS_FILE = 'transaksi.csv'

def init_data():
    if not os.path.exists(BOOKS_FILE):
        df = pd.DataFrame(columns=[
            'Kode Buku',
            'Judul Buku',
            'Penulis',
            'Penerbit',
            'Percetakan',
            'Tahun Terbit',
            'Stok'
        ])

        df.loc[0] = [
            'BK-001',
            'Laskar Pelangi',
            'Andrea Hirata',
            'Bentang Pustaka',
            'Bentang Printing',
            '2005',
            5
        ]

        df.loc[1] = [
            'BK-002',
            'Bumi Manusia',
            'Pramoedya Ananta Toer',
            'Lentera Dipantara',
            'Gramedia Printing',
            '1980',
            3
        ]

        df.to_csv(BOOKS_FILE, index=False)

    if not os.path.exists(MEMBERS_FILE):
        df = pd.DataFrame(columns=['ID Anggota', 'Username', 'Nama Lengkap'])
        df.loc[0] = ['AG-001', 'artika', 'Artika Ayu Permana']
        df.loc[1] = ['AG-002', 'budi', 'Budi Santoso']
        df.to_csv(MEMBERS_FILE, index=False)

    if not os.path.exists(TRANSACTIONS_FILE):
        df = pd.DataFrame(columns=[
            'ID Transaksi',
            'Username',
            'Kode Buku',
            'Tanggal Peminjaman',
            'Batas Tanggal Kembali',
            'Tanggal Kembali',
            'Status',
            'Denda'
        ])

        df.loc[0] = [
            'TR-001',
            'artika',
            'BK-001',
            '2026-06-15',
            '2026-06-22',
            '2026-06-22',
            'Selesai',
            0
        ]

        df.loc[1] = [
            'TR-002',
            'budi',
            'BK-002',
            '2026-06-20',
            '2026-06-27',
            '-',
            'Dipinjam',
            0
        ]

        df.to_csv(TRANSACTIONS_FILE, index=False)

def load_books():
    df = pd.read_csv(BOOKS_FILE)

    if 'Penerbit' not in df.columns:
        df['Penerbit'] = '-'

    if 'Percetakan' not in df.columns:
        df['Percetakan'] = '-'

    if 'Tahun Terbit' not in df.columns:
        df['Tahun Terbit'] = '-'

    df = df[
        [
            'Kode Buku',
            'Judul Buku',
            'Penulis',
            'Penerbit',
            'Percetakan',
            'Tahun Terbit',
            'Stok'
        ]
    ]

    df.to_csv(BOOKS_FILE, index=False)

    return df

def save_books(df):
    df.to_csv(BOOKS_FILE, index=False)

def load_members():
    return pd.read_csv(MEMBERS_FILE)

def save_members(df):
    df.to_csv(MEMBERS_FILE, index=False)

def load_transactions():
    df = pd.read_csv(TRANSACTIONS_FILE)

    if 'Batas Tanggal Kembali' not in df.columns:
        try:
            df['Batas Tanggal Kembali'] = (
                pd.to_datetime(df['Tanggal Peminjaman']).dt.date
                + pd.Timedelta(days=7)
            )
            df['Batas Tanggal Kembali'] = df['Batas Tanggal Kembali'].astype(str)
        except Exception:
            df['Batas Tanggal Kembali'] = df['Tanggal Peminjaman']

        df.to_csv(TRANSACTIONS_FILE, index=False)

    return df

def save_transactions(df):
    df.to_csv(TRANSACTIONS_FILE, index=False)
    