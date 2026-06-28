import streamlit as st
import data_manager as dm
import datetime
import pandas as pd

def render_sirkulasi():
    st.markdown("## Sirkulasi Perpustakaan")
    st.write("Kelola transaksi peminjaman buku baru dan proses pengembalian buku di satu tempat.")
    
    tx_df = dm.load_transactions()
    books_df = dm.load_books()
    members_df = dm.load_members()
    
    tab1, tab2 = st.tabs(["Peminjaman Baru", "Proses Pengembalian & Denda"])
    
    with tab1:
        st.markdown("### Input Peminjaman")
        with st.container(border=True):
            next_tx = len(tx_df) + 1
            auto_tx_id = f"TR-{str(next_tx).zfill(3)}"
            
            st.text_input("ID Transaksi (Otomatis)", value=auto_tx_id, disabled=True)
            
            if not members_df.empty and not books_df.empty:
                available_books = books_df[books_df['Stok'] > 0]
                
                if available_books.empty:
                    st.warning("Semua stok buku sedang kosong. Tidak dapat melakukan peminjaman.")
                else:
                    c1, c2 = st.columns(2)
                    with c1:
                        member_options = [f"{row['ID Anggota']} - {row['Username']}" for _, row in members_df.iterrows()]
                        selected_member_str = st.selectbox("Pilih Anggota Peminjam", member_options)
                        selected_username = selected_member_str.split(" - ")[1]
                        
                    with c2:
                        book_options = [f"{row['Kode Buku']} - {row['Judul Buku']}" for _, row in available_books.iterrows()]
                        selected_book_str = st.selectbox("Pilih Buku", book_options)
                        selected_book_code = selected_book_str.split(" - ")[0]
                    
                    st.info("Peminjaman default adalah 7 hari. Anda bisa menyesuaikannya di bawah ini.")
                    
                    c_date1, c_date2 = st.columns(2)
                    with c_date1:
                        custom_date = st.date_input("Tanggal Peminjaman", value=datetime.date.today())
                    with c_date2:
                        default_return = custom_date + datetime.timedelta(days=7)
                        max_return_date = st.date_input("Maksimal Tanggal Pengembalian", value=default_return)
                    
                    if st.button("Proses Transaksi Peminjaman", use_container_width=True, type="primary"):
                        today_str = custom_date.strftime("%Y-%m-%d")
                        max_return_str = max_return_date.strftime("%Y-%m-%d")
                        
                        new_row = {
                            'ID Transaksi': auto_tx_id,
                            'Username': selected_username,
                            'Kode Buku': selected_book_code,
                            'Tanggal Peminjaman': today_str,
                            'Tanggal Kembali': "-",
                            'Status': "Dipinjam",
                            'Denda': 0,
                            'Batas Tanggal Kembali': max_return_str
                        }
                        tx_df.loc[len(tx_df)] = new_row
                        dm.save_transactions(tx_df)
                        
                        books_df.loc[books_df['Kode Buku'] == selected_book_code, 'Stok'] -= 1
                        dm.save_books(books_df)
                        
                        st.session_state['last_action'] = f"Peminjaman Berhasil! ID: {auto_tx_id} | Username: {selected_username} | Buku: {selected_book_code}"
                        st.rerun()
            else:
                st.error("Data anggota atau data buku tidak tersedia di sistem.")
        
        st.markdown("### Buku yang Sedang Aktif Dipinjam")
        active_loans_view = tx_df[tx_df['Status'] == 'Dipinjam']
        if not active_loans_view.empty:
            full_active = pd.merge(active_loans_view, books_df[['Kode Buku', 'Judul Buku']], on='Kode Buku', how='left')
            display_active = full_active[['ID Transaksi', 'Username', 'Kode Buku', 'Judul Buku', 'Tanggal Peminjaman', 'Batas Tanggal Kembali']].fillna('-')
            st.dataframe(display_active, use_container_width=True, hide_index=True)
        else:
            st.info("Tidak ada buku yang sedang dipinjam saat ini.")

    with tab2:
        st.markdown("### Proses Pengembalian")
        
        if 'last_return_receipt' in st.session_state:
            st.success("Pengembalian Buku Berhasil Dikonfirmasi!")
            st.markdown(f"""
            <div style='background: #F0FDF4; padding: 15px; border-radius: 10px; margin-bottom: 20px; border: 1px solid #BBF7D0;'>
                <h5 style='margin-top: 0; color: #166534;'>🧾 NOTA PENGEMBALIAN & DENDA</h5>
                <p style='margin: 4px 0;'><b>ID Transaksi:</b> {st.session_state['last_return_receipt']['id']}</p>
                <p style='margin: 4px 0;'><b>Nama Anggota:</b> {st.session_state['last_return_receipt']['user']}</p>
                <p style='margin: 4px 0;'><b>Judul Buku:</b> {st.session_state['last_return_receipt']['title']}</p>
                <p style='margin: 4px 0;'><b>Total Denda Terbayar:</b> <span style='color: #DC2626; font-weight: bold;'>Rp {st.session_state['last_return_receipt']['denda']:,}</span></p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Tutup Nota / Segarkan Halaman"):
                del st.session_state['last_return_receipt']
                st.rerun()
                
        active_loans = tx_df[tx_df['Status'] == 'Dipinjam']
        
        if not active_loans.empty:
            with st.container(border=True):
                loan_options = [f"{row['ID Transaksi']} - {row['Username']} ({row['Kode Buku']})" for _, row in active_loans.iterrows()]
                selected_loan_str = st.selectbox("Pilih Transaksi Peminjaman yang akan Dikembalikan", loan_options)
                selected_tx_id = selected_loan_str.split(" - ")[0]
                
                row_tx = active_loans[active_loans['ID Transaksi'] == selected_tx_id].iloc[0]
                borrow_date_str = row_tx['Tanggal Peminjaman']
                
                try:
                    borrow_date = datetime.datetime.strptime(borrow_date_str, "%Y-%m-%d").date()
                except ValueError:
                    borrow_date = datetime.date.today()
                    
                max_return_str = row_tx.get('Batas Tanggal Kembali', None)
                try:
                    max_return_date = datetime.datetime.strptime(max_return_str, "%Y-%m-%d").date()
                except (ValueError, TypeError):
                    max_return_date = borrow_date + datetime.timedelta(days=7)

                return_date_input = st.date_input("Tanggal Pengembalian Riil", value=datetime.date.today())
                
                late_days = (return_date_input - max_return_date).days
                DENDA_PER_DAY = 2000
                calculated_denda = late_days * DENDA_PER_DAY if late_days > 0 else 0
                
                st.markdown("""
                <div style='background: #F8FAFC; padding: 15px; border-radius: 10px; margin-top: 10px; margin-bottom: 20px; border: 1px solid #E2E8F0;'>
                    <h5 style='margin-top: 0; color: #1E40AF;'>Detail Transaksi</h5>
                """, unsafe_allow_html=True)
                
                c3, c4, c5 = st.columns(3)
                with c3:
                    st.write(f"**Tgl Pinjam:**<br>{borrow_date_str}", unsafe_allow_html=True)
                with c4:
                    st.write(f"**Batas Pengembalian:**<br>{max_return_date.strftime('%Y-%m-%d')}", unsafe_allow_html=True)
                with c5:
                    if late_days > 0:
                        st.markdown(f"<span style='color: #EF4444; font-weight: bold;'>Terlambat {late_days} hari</span>", unsafe_allow_html=True)
                    else:
                        st.markdown("<span style='color: #10B981; font-weight: bold;'>Aman (Tepat Waktu)</span>", unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)
                
                denda_input = st.number_input("Total Denda (Otomatis Dihitung)", min_value=0, value=calculated_denda, step=500)
                
                if st.button("Konfirmasi Pengembalian", use_container_width=True, type="primary"):
                    return_date_str = return_date_input.strftime("%Y-%m-%d")
                    b_code = row_tx['Kode Buku']
                    
                    tx_df.loc[tx_df['ID Transaksi'] == selected_tx_id, 'Tanggal Kembali'] = return_date_str
                    tx_df.loc[tx_df['ID Transaksi'] == selected_tx_id, 'Status'] = 'Selesai'
                    tx_df.loc[tx_df['ID Transaksi'] == selected_tx_id, 'Denda'] = denda_input
                    dm.save_transactions(tx_df)
                    
                    books_df.loc[books_df['Kode Buku'] == b_code, 'Stok'] += 1
                    dm.save_books(books_df)
                    
                    book_title = books_df.loc[books_df['Kode Buku'] == b_code, 'Judul Buku'].values[0] if b_code in books_df['Kode Buku'].values else b_code
                    
                    st.session_state['last_return_receipt'] = {
                        'id': selected_tx_id,
                        'user': row_tx['Username'],
                        'title': book_title,
                        'denda': int(denda_input)
                    }
                    st.rerun()
        else:
            if 'last_return_receipt' not in st.session_state:
                st.info("Saat ini tidak ada transaksi peminjaman aktif yang perlu dikembalikan.")

        st.markdown("### Riwayat Pengembalian Buku (Hari Ini)")
        today_date_str = datetime.date.today().strftime("%Y-%m-%d")
        returned_today = tx_df[(tx_df['Status'] == 'Selesai') & (tx_df['Tanggal Kembali'] == today_date_str)]
        
        if not returned_today.empty:
            full_returned = pd.merge(returned_today, books_df[['Kode Buku', 'Judul Buku']], on='Kode Buku', how='left')
            display_returned = full_returned[['ID Transaksi', 'Username', 'Kode Buku', 'Judul Buku', 'Tanggal Peminjaman', 'Tanggal Kembali', 'Denda']].fillna('-')
            st.dataframe(display_returned, use_container_width=True, hide_index=True)
        else:
            st.info("Belum ada buku yang dikembalikan hari ini.")