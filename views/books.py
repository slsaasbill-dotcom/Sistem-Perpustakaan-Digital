import streamlit as st
import data_manager as dm

def render_books():
    st.markdown("## Katalog & Inventaris Buku")
    st.write("Kelola koleksi buku perpustakaan, tambah judul baru, atau perbarui data yang ada.")

    books_df = dm.load_books()

    col_m1, col_m2 = st.columns(2)

    with col_m1:
        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Total Judul Buku</p>
            <h2 style="color: #2563EB; margin: 0; font-size: 36px;">{len(books_df)}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col_m2:
        total_stok = books_df['Stok'].sum() if not books_df.empty else 0

        st.markdown(f"""
        <div style="background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 6px rgba(0,0,0,0.02); border: 1px solid #E2E8F0;">
            <p style="color: #64748B; font-weight: 600; margin-bottom: 5px;">Total Stok Tersedia</p>
            <h2 style="color: #10B981; margin: 0; font-size: 36px;">{total_stok}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "Tambah Buku",
        "Ubah Data Buku",
        "Hapus Buku"
    ])

    with tab1:
        st.markdown("### Tambah Data Buku Baru")

        with st.container(border=True):
            next_idx = len(books_df) + 1
            auto_code = f"BK-{str(next_idx).zfill(3)}"

            c1, c2 = st.columns(2)
            c3, c4 = st.columns(2)

            with c1:
                st.text_input(
                    "Kode Buku (Otomatis)",
                    value=auto_code,
                    disabled=True
                )
                judul = st.text_input("Judul Buku")

            with c2:
                penulis = st.text_input("Penulis Buku")
                tahun_terbit = st.text_input("Tahun Terbit", max_chars=4)

            with c3:
                penerbit = st.text_input("Penerbit")

            with c4:
                percetakan = st.text_input("Percetakan")

            stok = st.number_input(
                "Stok Awal",
                min_value=1,
                value=1
            )

            if st.button(
                "Simpan Data Buku",
                use_container_width=True,
                type="primary"
            ):
                if judul and penulis and penerbit and percetakan and tahun_terbit:
                    books_df.loc[len(books_df)] = [
                        auto_code,
                        judul,
                        penulis,
                        penerbit,
                        percetakan,
                        tahun_terbit,
                        int(stok)
                    ]
                    dm.save_books(books_df)
                    st.success("Buku Berhasil Ditambahkan!")
                    st.rerun()
                else:
                    st.error("Semua data harus diisi!")

    with tab2:
        st.markdown("### Ubah Data Buku")

        if not books_df.empty:
            with st.container(border=True):
                selected_code = st.selectbox(
                    "Pilih Kode Buku",
                    books_df["Kode Buku"].values,
                    key="edit_buku"
                )

                row = books_df[
                    books_df["Kode Buku"] == selected_code
                ].iloc[0]

                c1, c2 = st.columns(2)
                c3, c4 = st.columns(2)

                with c1:
                    judul_baru = st.text_input(
                        "Judul Buku",
                        value=row["Judul Buku"]
                    )
                    penulis_baru = st.text_input(
                        "Penulis",
                        value=row["Penulis"]
                    )

                with c2:
                    penerbit_baru = st.text_input(
                        "Penerbit",
                        value=row.get("Penerbit", "-")
                    )
                    percetakan_baru = st.text_input(
                        "Percetakan",
                        value=row.get("Percetakan", "-")
                    )

                with c3:
                    tahun_baru = st.text_input(
                        "Tahun Terbit",
                        value=str(row.get("Tahun Terbit", "-")),
                        max_chars=4
                    )
                    stok_baru = st.number_input(
                        "Stok",
                        min_value=0,
                        value=int(row["Stok"])
                    )

                if st.button(
                    "Update Data Buku",
                    use_container_width=True,
                    type="primary"
                ):
                    books_df.loc[
                        books_df["Kode Buku"] == selected_code,
                        [
                            "Judul Buku",
                            "Penulis",
                            "Penerbit",
                            "Percetakan",
                            "Tahun Terbit",
                            "Stok"
                        ]
                    ] = [
                        judul_baru,
                        penulis_baru,
                        penerbit_baru,
                        percetakan_baru,
                        tahun_baru,
                        int(stok_baru)
                    ]
                    dm.save_books(books_df)
                    st.success("Data Buku Berhasil Diperbarui!")
                    st.rerun()
        else:
            st.info("Katalog buku masih kosong.")

    with tab3:
        st.markdown("### Hapus Data Buku")

        if not books_df.empty:
            with st.container(border=True):
                del_code = st.selectbox(
                    "Pilih Kode Buku yang akan dihapus",
                    books_df["Kode Buku"].values,
                    key="del_buku"
                )

                row = books_df[
                    books_df["Kode Buku"] == del_code
                ].iloc[0]

                st.warning(
                    f"Apakah Anda yakin ingin menghapus buku: **{row['Judul Buku']}**?"
                )

                confirm = st.checkbox("Ya, Saya Yakin")

                if st.button(
                    "Hapus Buku",
                    use_container_width=True
                ):
                    if confirm:
                        books_df = books_df[
                            books_df["Kode Buku"] != del_code
                        ]
                        dm.save_books(books_df)
                        st.success("Buku berhasil dihapus dari sistem!")
                        st.rerun()
                    else:
                        st.error("Harap centang konfirmasi terlebih dahulu!")
        else:
            st.info("Katalog buku masih kosong.")

    st.write("---")
    st.markdown("### Katalog Buku Saat Ini")
    st.dataframe(
        books_df,
        use_container_width=True,
        hide_index=True
    )