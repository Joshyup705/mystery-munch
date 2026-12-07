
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
    "nama": "Fakultas Rumpun Ilmu Kesehatan",
    "singkatan": "RIK",
    "ikon": "📊",
    "warung": [
        {
            "id": "wrg_2_1",
            "nama": "UI Noodles (Mie Ayam)",
            "menu": [
                {"id": "mnu_201", "nama": "Mie Ayam Original", "kategori": "makanan_berat", "harga": 17000, "ikon": "🍜"},
                {"id": "mnu_202", "nama": "Mie Ayam Telur", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍜"},
                {"id": "mnu_203", "nama": "Mie Ayam Mercon", "kategori": "makanan_berat", "harga": 20000, "ikon": "🌶️"},
                {"id": "mnu_204", "nama": "Mie Ayam Pangsit", "kategori": "makanan_berat", "harga": 22000, "ikon": "🍜"},
                {"id": "mnu_205", "nama": "Mie Ayam Bakso", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍜"},
                {"id": "mnu_206", "nama": "Mie Ayam Katsu", "kategori": "makanan_berat", "harga": 24000, "ikon": "🍜"},
                {"id": "mnu_207", "nama": "Mie Ayam Rebus", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍜"},
                {"id": "mnu_208", "nama": "Mie Ayam Tumis", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍜"},
                {"id": "mnu_209", "nama": "Zoupa Soup", "kategori": "snack", "harga": 15000, "ikon": "🥣"},
            ],
        },
        {
            "id": "wrg_2_2",
            "nama": "Kedai Mamih",
            "menu": [
                {"id": "mnu_210", "nama": "Chicken Steak", "kategori": "makanan_berat", "harga": 20000, "ikon": "🥩"},
                {"id": "mnu_211", "nama": "Bakwan Malang", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍲"},
                {"id": "mnu_212", "nama": "Pasta", "kategori": "makanan_berat", "harga": 25000, "ikon": "🍝"},
                {"id": "mnu_213", "nama": "Seblak", "kategori": "makanan_berat", "harga": 20000, "ikon": "🌶️"},
            ],
        },
        {
            "id": "wrg_2_3",
            "nama": "Warung Pempek Q-To",
            "menu": [
                {"id": "mnu_214", "nama": "Pempek", "kategori": "makanan_berat", "harga": 20000, "ikon": "🐟"},
                {"id": "mnu_215", "nama": "Mie Bakso", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍜"},
                {"id": "mnu_216", "nama": "Nasi Telur Chicken Strips", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍳"},
                {"id": "mnu_217", "nama": "Nasi Bakar / Onigiri", "kategori": "makanan_berat", "harga": 15000, "ikon": "🍙"},
            ],
        },
        {
            "id": "wrg_2_4",
            "nama": "Dapur Geulis",
            "menu": [
                {"id": "mnu_218", "nama": "Nasi + Soto Betawi + Perkedel", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍲"},
                {"id": "mnu_219", "nama": "Nasi + Soto Ayam + Perkedel", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍲"},
                {"id": "mnu_220", "nama": "Nasi + Soto Mie Bogor + Perkedel", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍜"},
                {"id": "mnu_221", "nama": "Nasi + Sop Daging + Perkedel", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍲"},
            ],
        },
        {
            "id": "wrg_2_5",
            "nama": "Krespi #π",
            "menu": [
                {"id": "mnu_222", "nama": "Gohyong", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍢"},
                {"id": "mnu_223", "nama": "Wonton Chili Oil", "kategori": "makanan_berat", "harga": 15000, "ikon": "🥟"},
                {"id": "mnu_224", "nama": "Ayam ala Shihlin", "kategori": "makanan_berat", "harga": 15000, "ikon": "🍗"},
                {"id": "mnu_225", "nama": "Fruit Sando", "kategori": "dessert", "harga": 10000, "ikon": "🥪"},
                {"id": "mnu_226", "nama": "Nasi", "kategori": "makanan_berat", "harga": 5000, "ikon": "🍚"},
            ],
        },
        {
            "id": "wrg_2_6",
            "nama": "Piring Putih Pondok Makan Jawir",
            "menu": [
                {"id": "mnu_227", "nama": "Chicken Steak", "kategori": "makanan_berat", "harga": 18000, "ikon": "🥩"},
                {"id": "mnu_228", "nama": "Tuna Crispy", "kategori": "makanan_berat", "harga": 18000, "ikon": "🐟"},
                {"id": "mnu_229", "nama": "Chicken Tempura", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍤"},
                {"id": "mnu_230", "nama": "Dory Crispy", "kategori": "makanan_berat", "harga": 18000, "ikon": "🐟"},
                {"id": "mnu_231", "nama": "Chicken Fillet", "kategori": "makanan_berat", "harga": 18000, "ikon": "🍗"},
                {"id": "mnu_232", "nama": "Tuna Fillet", "kategori": "makanan_berat", "harga": 18000, "ikon": "🐟"},
            ],
        },
        {
            "id": "wrg_2_7",
            "nama": "Booth Matahari",
            "menu": [
                {"id": "mnu_233", "nama": "Nasi Hainan Ayam Ori", "kategori": "makanan_berat", "harga": 24000, "ikon": "🍗"},
                {"id": "mnu_234", "nama": "Nasi Hainan Ayam Pandan", "kategori": "makanan_berat", "harga": 23500, "ikon": "🍗"},
                {"id": "mnu_235", "nama": "Nasi Hainan Aneka Seafood", "kategori": "makanan_berat", "harga": 22500, "ikon": "🦐"},
                {"id": "mnu_236", "nama": "Nasi Hainan Cumi Bakar", "kategori": "makanan_berat", "harga": 23000, "ikon": "🦑"},
            ],
        },
        {
            "id": "wrg_2_8",
            "nama": "Ramen Kuah (DBE)",
            "menu": [
                {"id": "mnu_237", "nama": "Aka Ramen", "kategori": "makanan_berat", "harga": 21000, "ikon": "🍜"},
                {"id": "mnu_238", "nama": "Miso Ramen", "kategori": "makanan_berat", "harga": 21000, "ikon": "🍜"},
                {"id": "mnu_239", "nama": "Yaki Dry Ramen", "kategori": "makanan_berat", "harga": 19000, "ikon": "🍜"},
                {"id": "mnu_240", "nama": "Tori Paitan", "kategori": "makanan_berat", "harga": 21000, "ikon": "🍜"},
                {"id": "mnu_241", "nama": "Sandwich", "kategori": "snack", "harga": 18000, "ikon": "🥪"},
                {"id": "mnu_242", "nama": "Yakitori", "kategori": "snack", "harga": 20000, "ikon": "🍢"},
                {"id": "mnu_243", "nama": "Ramen Kuah Complete", "kategori": "makanan_berat", "harga": 23000, "ikon": "🍜"},
            ],
        },
        {
            "id": "wrg_2_9",
            "nama": "Mile 32 Café",
            "menu": [
                {"id": "mnu_244", "nama": "Chicken Katsu Rice", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍛"},
                {"id": "mnu_245", "nama": "Dori Katsu Rice", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍛"},
                {"id": "mnu_246", "nama": "Ayam Fillet Dower", "kategori": "makanan_berat", "harga": 20000, "ikon": "🍗"},
                {"id": "mnu_247", "nama": "Soft Cookies", "kategori": "dessert", "harga": 11000, "ikon": "🍪"},
                {"id": "mnu_248", "nama": "Brownies", "kategori": "dessert", "harga": 11000, "ikon": "🍫"},
                {"id": "mnu_249", "nama": "Cheese Tart", "kategori": "dessert", "harga": 11000, "ikon": "🧀"},
                {"id": "mnu_250", "nama": "Bread", "kategori": "snack", "harga": 11000, "ikon": "🍞"},
                {"id": "mnu_251", "nama": "Coffee Latte", "kategori": "minuman", "harga": 20000, "ikon": "☕"},
                {"id": "mnu_252", "nama": "Americano Coffee", "kategori": "minuman", "harga": 19000, "ikon": "☕"},
                {"id": "mnu_253", "nama": "Matcha", "kategori": "minuman", "harga": 18000, "ikon": "🍵"},
                {"id": "mnu_254", "nama": "Special Tea", "kategori": "minuman", "harga": 18000, "ikon": "🫖"},
                {"id": "mnu_255", "nama": "Pour Over", "kategori": "minuman", "harga": 19000, "ikon": "☕"},
                {"id": "mnu_256", "nama": "Japanese Coffee", "kategori": "minuman", "harga": 19000, "ikon": "☕"},
                {"id": "mnu_257", "nama": "Coffee Mocktail", "kategori": "minuman", "harga": 19000, "ikon": "🍹"},
            ],
        },
        {
            "id": "wrg_2_10",
            "nama": "Pecel Pincuk",
            "menu": [
                {"id": "mnu_258", "nama": "Sate Ayam + Lontong/Nasi", "kategori": "makanan_berat", "harga": 25000, "ikon": "🍢"},
                {"id": "mnu_259", "nama": "Pecel Pincuk + Nasi/Lontong", "kategori": "makanan_berat", "harga": 15000, "ikon": "🥗"},
            ],
        }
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

