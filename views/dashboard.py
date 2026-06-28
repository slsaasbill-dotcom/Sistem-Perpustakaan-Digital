import streamlit as st
import data_manager as dm
import pandas as pd

def render_dashboard():
    # Welcome & Top Metrics
    st.markdown("<div style='font-size: 24px; font-weight: 700; margin-bottom: 20px;'>Ringkasan Sistem</div>", unsafe_allow_html=True)
    
    books_df = dm.load_books()
    members_df = dm.load_members()
    tx_df = dm.load_transactions()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Total Katalog Buku</p>
            <h2 style="color: #2563EB; margin: 0; font-size: 36px;">{len(books_df)}</h2>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Anggota Aktif</p>
            <h2 style="color: #10B981; margin: 0; font-size: 36px;">{len(members_df)}</h2>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        active_loans = len(tx_df[tx_df['Status'] == 'Dipinjam']) if not tx_df.empty else 0
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Peminjaman Berlangsung</p>
            <h2 style="color: #F59E0B; margin: 0; font-size: 36px;">{active_loans}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Recent Transactions Table
    st.markdown("<div style='font-size: 20px; font-weight: 600; margin-bottom: 15px;'>Aktivitas Transaksi Terbaru</div>", unsafe_allow_html=True)
    
    if tx_df.empty:
        st.info("Belum ada riwayat transaksi.")
    else:
        # Get the latest 5 transactions, sort descending by ID
        recent_tx = tx_df.iloc[::-1].head(5)
        st.dataframe(recent_tx, use_container_width=True, hide_index=True)
