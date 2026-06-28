import streamlit as st
import data_manager as dm

def render_members():
    st.markdown("## Pengelolaan Data Anggota")
    st.write("Kelola pendaftaran anggota perpustakaan dan data pengguna aktif.")
    
    members_df = dm.load_members()
    
    # Summary Metrics
    col_m1, col_m2 = st.columns([1, 1])
    with col_m1:
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Total Anggota Terdaftar</p>
            <h2 style="color: #10B981; margin: 0; font-size: 36px;">{len(members_df)}</h2>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Tambah Anggota", "Ubah Profil", "Hapus Anggota"])
    
    with tab1:
        st.markdown("### Tambah Anggota Baru")
        with st.container(border=True):
            next_id = len(members_df) + 1
            auto_id = f"AG-{str(next_id).zfill(3)}"
            
            c1, c2 = st.columns(2)
            with c1:
                st.text_input("ID Anggota (Otomatis)", value=auto_id, disabled=True)
                u_member = st.text_input("Username")
            with c2:
                n_member = st.text_input("Nama Lengkap")
                
            if st.button("Simpan Anggota Baru", use_container_width=True, type="primary"):
                if u_member and n_member:
                    if u_member in members_df['Username'].values:
                        st.error("Username sudah terdaftar! Pilih username lain.")
                    else:
                        members_df.loc[len(members_df)] = [auto_id, u_member, n_member]
                        dm.save_members(members_df)
                        st.success("Anggota Baru Tersimpan!")
                        st.rerun()
                else:
                    st.error("Form wajib diisi semua!")
                    
    with tab2:
        st.markdown("### Ubah Username Anggota")
        if not members_df.empty:
            with st.container(border=True):
                sel_id = st.selectbox("Pilih ID Anggota", members_df['ID Anggota'].values, key="edit_member")
                row_member = members_df[members_df['ID Anggota'] == sel_id].iloc[0]
                
                c1, c2 = st.columns(2)
                with c1:
                    st.text_input("Nama Lengkap", value=row_member['Nama Lengkap'], disabled=True)
                with c2:
                    u_baru = st.text_input("Username Baru", value=row_member['Username'])
                    
                if st.button("Update Username", use_container_width=True, type="primary"):
                    if u_baru:
                        members_df.loc[members_df['ID Anggota'] == sel_id, 'Username'] = u_baru
                        dm.save_members(members_df)
                        st.success("Username Anggota Terupdate!")
                        st.rerun()
                    else:
                        st.error("Username tidak boleh kosong!")
        else:
            st.info("Tidak ada anggota terdaftar.")
            
    with tab3:
        st.markdown("### Hapus Anggota")
        if not members_df.empty:
            with st.container(border=True):
                del_id = st.selectbox("Pilih ID Anggota yang dihapus", members_df['ID Anggota'].values, key="del_member")
                row_member_del = members_df[members_df['ID Anggota'] == del_id].iloc[0]
                
                st.warning(f"Yakin ingin menghapus anggota: **{row_member_del['Nama Lengkap']}**?")
                confirm_del = st.checkbox("Ya, saya yakin ingin menghapus anggota ini.")
                
                if st.button("Hapus Anggota", use_container_width=True):
                    if confirm_del:
                        members_df = members_df[members_df['ID Anggota'] != del_id]
                        dm.save_members(members_df)
                        st.success("Anggota Berhasil Dihapus.")
                        st.rerun()
                    else:
                        st.error("Harap centang konfirmasi peringatan!")
        else:
            st.info("Tidak ada anggota terdaftar.")
            
    st.write("---")
    st.markdown("### Daftar Anggota Aktif")
    st.dataframe(members_df, use_container_width=True, hide_index=True)
