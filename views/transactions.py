import streamlit as st
import data_manager as dm
import pandas as pd

def render_transactions():
    st.markdown("## Laporan Riwayat Peminjaman")
    st.write("Lihat seluruh aktivitas peminjaman dan pengembalian perpustakaan.")
    
    tx_df = dm.load_transactions()
    books_df = dm.load_books()
    
    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Total Transaksi</p>
            <h2 style="color: #2563EB; margin: 0; font-size: 36px;">{len(tx_df)}</h2>
        </div>
        """, unsafe_allow_html=True)
    with col_m2:
        aktif = len(tx_df[tx_df['Status'] == 'Dipinjam']) if not tx_df.empty else 0
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Peminjaman Aktif</p>
            <h2 style="color: #F59E0B; margin: 0; font-size: 36px;">{aktif}</h2>
        </div>
        """, unsafe_allow_html=True)
    with col_m3:
        selesai = len(tx_df[tx_df['Status'] == 'Selesai']) if not tx_df.empty else 0
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Peminjaman Selesai</p>
            <h2 style="color: #10B981; margin: 0; font-size: 36px;">{selesai}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if tx_df.empty:
        st.info("Belum ada riwayat transaksi.")
    else:
        full_report = pd.merge(
            tx_df, 
            books_df[['Kode Buku', 'Judul Buku', 'Percetakan']], 
            on='Kode Buku', 
            how='left'
        )

        full_report['Tanggal Peminjaman'] = pd.to_datetime(full_report['Tanggal Peminjaman'], errors='coerce')

        col_filter1, col_filter2 = st.columns(2)
        with col_filter1:
            filter_status = st.selectbox("Filter berdasarkan status:", ["Semua", "Dipinjam", "Selesai"])
        with col_filter2:
            filter_periode = st.selectbox("Filter berdasarkan periode waktu:", ["Semua Riwayat", "Laporan Minggu Ini", "Laporan Bulan Ini"])

        if filter_status != "Semua":
            full_report = full_report[full_report['Status'] == filter_status]

        current_date = pd.Timestamp.now()
        if filter_periode == "Laporan Minggu Ini":
            start_of_week = current_date - pd.Timedelta(days=current_date.dayofweek)
            full_report = full_report[full_report['Tanggal Peminjaman'] >= start_of_week]
        elif filter_periode == "Laporan Bulan Ini":
            start_of_month = current_date.replace(day=1)
            full_report = full_report[full_report['Tanggal Peminjaman'] >= start_of_month]

        full_report['Tanggal Peminjaman'] = full_report['Tanggal Peminjaman'].dt.strftime('%Y-%m-%d')

        display_cols = [
            'ID Transaksi', 'Username', 'Kode Buku', 'Judul Buku', 'Percetakan',
            'Tanggal Peminjaman', 'Batas Tanggal Kembali', 'Tanggal Kembali', 
            'Status', 'Denda'
        ]
        
        available_cols = [col for col in display_cols if col in full_report.columns]
        display_df = full_report[available_cols]
        display_df = display_df.fillna('-')
            
        st.dataframe(display_df, use_container_width=True, hide_index=True)