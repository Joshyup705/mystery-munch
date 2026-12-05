
# data.py
# ==============================================================================
# TEMPLATE DATA KANTIN, WARUNG, MENU, & ATURAN PERMAINAN - MYSTERY MUNCH
# Ganti isi FACULTIES di bawah ini dengan data kantin yang asli.
# ==============================================================================

GAME_CONFIG = {
    "poin_makan_berat": 10,       # Poin dasar Mode Makan Siang & Paket Komplit
    "poin_jajan": 5,              # Poin dasar Mode Jajan / Ngemil
    "poin_foto": 40,              # Bonus jika mengunggah foto bukti
    "poin_review": 20,            # Bonus jika menulis review minimal 15 karakter
    "min_karakter_review": 15,    # Batas minimal karakter agar dapat poin review
    "poin_fakultas_baru": 50,     # Bonus kunjungan pertama kali ke suatu fakultas
    "biaya_reroll": 20,           # Potongan poin setelah jatah reroll gratis habis
    "jatah_reroll_harian": 1,     # Jatah reroll gratis per hari
    "rasio_poin_ulangan": 0.5,    # 50% poin jika menu yang sama diselesaikan ulang
    "bobot_gacha_misteri": 0.80,  # 80% peluang muncul menu Misteri/Terkunci
    "batas_riwayat_anti_repeat": 8,  # Mencegah 8 menu terakhir langsung terulang
}

LEVELS = [
    {"min_poin": 0, "gelar": "Maba Kelaparan", "ikon": "🐣"},
    {"min_poin": 100, "gelar": "Pemburu Diskon", "ikon": "🧭"},
    {"min_poin": 250, "gelar": "Sepuh Kantin", "ikon": "👑"},
    {"min_poin": 500, "gelar": "Penakluk 5 Fakultas", "ikon": "🏆"},
]

# Kategori menu yang valid:
# - "makanan_berat" : muncul di Mode Makan Siang & Paket Komplit
# - "minuman"       : pasangan minuman di Paket Komplit & muncul di Mode Jajan
# - "snack"         : muncul di Mode Jajan
# - "dessert"       : muncul di Mode Jajan

FACULTIES = [
    {
        "id": "fak_1",
        "nama": "Fakultas Teknik",
        "singkatan": "FT",
        "ikon": "⚙️",
        "warung": [
            {
                "id": "wrg_1_1",
                "nama": "Warung Geprek Mesin",
                "menu": [
                    {"id": "mnu_101", "nama": "Nasi Ayam Geprek Sambal Bawang", "kategori": "makanan_berat", "harga": 15000, "ikon": "🍗"},
                    {"id": "mnu_102", "nama": "Nasi Telur Dadar Krispi", "kategori": "makanan_berat", "harga": 10000, "ikon": "🍳"},
                    {"id": "mnu_103", "nama": "Es Teh Jumbo", "kategori": "minuman", "harga": 4000, "ikon": "🧊"},
                    {"id": "mnu_104", "nama": "Tahu Walik Pedas", "kategori": "snack", "harga": 6000, "ikon": "🥟"},
                ],
            },
            {
                "id": "wrg_1_2",
                "nama": "Mie Ayam & Bakso Pak Kumis",
                # Contoh warung tanpa item minuman (untuk menguji Fallback Rule Paket Komplit)
                "menu": [
                    {"id": "mnu_105", "nama": "Mie Ayam Bakso Urat", "kategori": "makanan_berat", "harga": 14000, "ikon": "🍜"},
                    {"id": "mnu_106", "nama": "Bakso Komplit", "kategori": "makanan_berat", "harga": 15000, "ikon": "🥣"},
                    {"id": "mnu_107", "nama": "Pangsit Goreng", "kategori": "snack", "harga": 5000, "ikon": "🥠"},
                ],
            },
        ],
    },
    {
        "id": "fak_2",
        "nama": "Fakultas Ekonomi & Bisnis",
        "singkatan": "FEB",
        "ikon": "📊",
        "warung": [
            {
                "id": "wrg_2_1",
                "nama": "Dapur Rice Bowl Cuan",
                "menu": [
                    {"id": "mnu_201", "nama": "Chicken Teriyaki Rice Bowl", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍛"},
                    {"id": "mnu_202", "nama": "Beef Blackpepper Bowl", "kategori": "makanan_berat", "harga": 22000, "ikon": "🥩"},
                    {"id": "mnu_203", "nama": "Es Kopi Susu Gula Aren", "kategori": "minuman", "harga": 10000, "ikon": "🧋"},
                    {"id": "mnu_204", "nama": "Puding Cokelat Vla", "kategori": "dessert", "harga": 7000, "ikon": "🍮"},
                ],
            },
            {
                "id": "wrg_2_2",
                "nama": "Warung Soto & Penyetan Bu Rini",
                "menu": [
                    {"id": "mnu_205", "nama": "Soto Ayam Lamongan", "kategori": "makanan_berat", "harga": 13000, "ikon": "🍲"},
                    {"id": "mnu_206", "nama": "Es Jeruk Peras", "kategori": "minuman", "harga": 5000, "ikon": "🍊"},
                    {"id": "mnu_207", "nama": "Tempe Mendoan Hangat", "kategori": "snack", "harga": 5000, "ikon": "🍘"},
                ],
            },
        ],
    },
    {
        "id": "fak_3",
        "nama": "Fakultas MIPA",
        "singkatan": "FMIPA",
        "ikon": "🧪",
        "warung": [
            {
                "id": "wrg_3_1",
                "nama": "Warteg Katalis",
                "menu": [
                    {"id": "mnu_301", "nama": "Nasi Rames Tongkol Balado", "kategori": "makanan_berat", "harga": 12000, "ikon": "🐟"},
                    {"id": "mnu_302", "nama": "Nasi Sayur Sop & Perkedel", "kategori": "makanan_berat", "harga": 11000, "ikon": "🥗"},
                    {"id": "mnu_303", "nama": "Es Nutrisari Jeruk", "kategori": "minuman", "harga": 4000, "ikon": "🥤"},
                ],
            },
            {
                "id": "wrg_3_2",
                "nama": "Kedai Roti & Jus Molekul",
                "menu": [
                    {"id": "mnu_304", "nama": "Nasi Goreng Kampung", "kategori": "makanan_berat", "harga": 14000, "ikon": "🍚"},
                    {"id": "mnu_305", "nama": "Roti Bakar Cokelat Keju", "kategori": "snack", "harga": 9000, "ikon": "🍞"},
                    {"id": "mnu_306", "nama": "Jus Alpukat Kocok", "kategori": "minuman", "harga": 10000, "ikon": "🥑"},
                    {"id": "mnu_307", "nama": "Es Pisang Ijo", "kategori": "dessert", "harga": 9000, "ikon": "🍨"},
                ],
            },
        ],
    },
    {
        "id": "fak_4",
        "nama": "Fakultas Ilmu Budaya",
        "singkatan": "FIB",
        "ikon": "🎭",
        "warung": [
            {
                "id": "wrg_4_1",
                "nama": "Warung Pecel Sastra",
                "menu": [
                    {"id": "mnu_401", "nama": "Nasi Pecel Madiun + Rempeyek", "kategori": "makanan_berat", "harga": 12000, "ikon": "🥬"},
                    {"id": "mnu_402", "nama": "Gado-Gado Lontong", "kategori": "makanan_berat", "harga": 13000, "ikon": "🥙"},
                    {"id": "mnu_403", "nama": "Es Dawet Ayu", "kategori": "dessert", "harga": 6000, "ikon": "🍧"},
                ],
            },
            {
                "id": "wrg_4_2",
                "nama": "Kopi & Dimsum Pujangga",
                "menu": [
                    {"id": "mnu_404", "nama": "Nasi Katsu Kari Jepang", "kategori": "makanan_berat", "harga": 17000, "ikon": "🍛"},
                    {"id": "mnu_405", "nama": "Dimsum Ayam Udang (4 pcs)", "kategori": "snack", "harga": 11000, "ikon": "🥟"},
                    {"id": "mnu_406", "nama": "Teh Tarik Dingin", "kategori": "minuman", "harga": 7000, "ikon": "🧋"},
                ],
            },
        ],
    },
    {
        "id": "fak_5",
        "nama": "Fakultas Hukum",
        "singkatan": "FH",
        "ikon": "⚖️",
        "warung": [
            {
                "id": "wrg_5_1",
                "nama": "Kantin Nasi Padang Pasal 1",
                "menu": [
                    {"id": "mnu_501", "nama": "Nasi Padang Rendang", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍖"},
                    {"id": "mnu_502", "nama": "Nasi Padang Ayam Pop", "kategori": "makanan_berat", "harga": 17000, "ikon": "🍗"},
                    {"id": "mnu_503", "nama": "Teh Talua / Es Teh Tawar", "kategori": "minuman", "harga": 4000, "ikon": "🍵"},
                ],
            },
            {
                "id": "wrg_5_2",
                "nama": "Batagor & Siomay Konstitusi",
                "menu": [
                    {"id": "mnu_504", "nama": "Nasi Goreng Gila", "kategori": "makanan_berat", "harga": 15000, "ikon": "🍳"},
                    {"id": "mnu_505", "nama": "Batagor Bumbu Kacang", "kategori": "snack", "harga": 10000, "ikon": "🍢"},
                    {"id": "mnu_506", "nama": "Es Lemon Tea", "kategori": "minuman", "harga": 5000, "ikon": "🍋"},
                ],
            },
        ],
    },
]

