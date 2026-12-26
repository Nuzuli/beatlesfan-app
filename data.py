"""Data diskografi + lagu terkenal The Beatles untuk BeatlesFan v0.1.0.

Cerita singkat ditulis sendiri dalam bahasa Indonesia. Tanpa lirik,
tanpa logo, tanpa cover album, tanpa foto personel: tombol dengarkan
membuka pencarian resmi YouTube/Spotify. Aplikasi fan tribute TIDAK
RESMI, tidak berafiliasi dengan band, Apple Corps, atau labelnya.
"""

from urllib.parse import quote_plus

BAND = "The Beatles"

ABOUT = (
    "The Beatles adalah band rock dari Liverpool, Inggris, dibentuk "
    "tahun 1960 oleh John Lennon, Paul McCartney, George Harrison, "
    "dan Ringo Starr. Dalam waktu sekitar delapan tahun rekaman, "
    "mereka mengubah musik pop selamanya: dari rock and roll ceria "
    "awal 60-an sampai eksperimen studio yang membuka jalan bagi "
    "hampir semua band sesudahnya. Penjualan album mereka adalah "
    "yang tertinggi sepanjang masa, dan lagu-lagunya masih didengar "
    "lintas generasi sampai hari ini.\n\n"
    "Aplikasi ini fan tribute TIDAK RESMI buatan penggemar, gratis, "
    "dan tidak berafiliasi dengan The Beatles, Apple Corps, atau "
    "labelnya. Tidak ada audio, lirik, logo, atau cover album di "
    "dalamnya; tombol dengarkan membuka YouTube/Spotify resmi."
)

ALBUMS = [
    {
        "title": "Please Please Me",
        "year": 1963,
        "story": (
            "Album debut yang sebagian besar direkam dalam satu hari "
            "saja di studio Abbey Road. Energinya mentah dan muda, "
            "persis seperti penampilan panggung mereka di klub-klub "
            "Liverpool dan Hamburg. Dari sinilah Beatlemania mulai."
        ),
    },
    {
        "title": "With the Beatles",
        "year": 1963,
        "story": (
            "Album kedua yang dirilis di tahun yang sama, ketika "
            "demam Beatles sedang meledak di Inggris. Isinya campuran "
            "lagu sendiri dan cover lagu soul Amerika yang mereka "
            "cintai sejak remaja."
        ),
    },
    {
        "title": "A Hard Day's Night",
        "year": 1964,
        "story": (
            "Album pertama yang seluruh lagunya tulisan Lennon dan "
            "McCartney, sekaligus soundtrack film pertama mereka. "
            "Judulnya berasal dari celetukan Ringo yang kelelahan "
            "setelah syuting seharian."
        ),
    },
    {
        "title": "Beatles for Sale",
        "year": 1964,
        "story": (
            "Direkam di sela jadwal tur yang melelahkan, album ini "
            "terasa lebih murung dan dewasa. Lagu-lagu country dan "
            "balada sedihnya menunjukkan mereka mulai lelah jadi "
            "idola remaja."
        ),
    },
    {
        "title": "Help!",
        "year": 1965,
        "story": (
            "Soundtrack film kedua mereka, tapi isinya jauh lebih "
            "dalam dari sekadar lagu film. Di album inilah ada balada "
            "akustik yang kemudian jadi lagu paling banyak dicover "
            "sepanjang masa."
        ),
    },
    {
        "title": "Rubber Soul",
        "year": 1965,
        "story": (
            "Titik balik besar: lagu-lagunya makin puitis, aransemen "
            "makin berani, dan pengaruh folk serta soul terasa kuat. "
            "Banyak musisi menyebut album ini awal Beatles yang "
            "dewasa secara artistik."
        ),
    },
    {
        "title": "Revolver",
        "year": 1966,
        "story": (
            "Album paling berani pada masanya: pita rekaman diputar "
            "terbalik, ada kuartet gesek, pengaruh musik India, dan "
            "lagu penutup yang psikedelik. Sering bersaing dengan "
            "Sgt. Pepper sebagai album terbaik mereka."
        ),
    },
    {
        "title": "Sgt. Pepper's Lonely Hearts Club Band",
        "year": 1967,
        "story": (
            "Album konsep yang mengubah cara dunia memandang album "
            "pop: bukan kumpulan single, tapi karya utuh. Direkam "
            "berbulan-bulan di studio setelah mereka berhenti tur, "
            "dan jadi lambang era Summer of Love."
        ),
    },
    {
        "title": "Magical Mystery Tour",
        "year": 1967,
        "story": (
            "Awalnya EP soundtrack film televisi di Inggris, lalu "
            "dijadikan album penuh di Amerika dengan tambahan single-"
            "single besar tahun itu. Versi album inilah yang "
            "sekarang dianggap bagian dari diskografi utama."
        ),
    },
    {
        "title": "The Beatles (White Album)",
        "year": 1968,
        "story": (
            "Album ganda bersampul putih polos berisi 30 lagu yang "
            "sangat beragam, dari balada lembut sampai rock paling "
            "keras mereka. Di baliknya, keempat personel mulai "
            "berjalan dengan arah masing-masing."
        ),
    },
    {
        "title": "Yellow Submarine",
        "year": 1969,
        "story": (
            "Soundtrack film animasi mereka. Separuh album berisi "
            "lagu Beatles, separuhnya musik orkestra gubahan produser "
            "George Martin. Lagu judulnya sudah lebih dulu terkenal "
            "tiga tahun sebelumnya."
        ),
    },
    {
        "title": "Abbey Road",
        "year": 1969,
        "story": (
            "Album terakhir yang mereka rekam bersama, ditutup medley "
            "panjang yang megah di sisi kedua. Foto penyeberangan "
            "jalan di sampulnya jadi salah satu gambar paling "
            "ditiru dalam sejarah musik."
        ),
    },
    {
        "title": "Let It Be",
        "year": 1970,
        "story": (
            "Direkam sebelum Abbey Road tapi dirilis paling akhir, "
            "saat band sudah bubar. Album ini lahir dari proyek "
            "kembali ke akar yang penuh ketegangan, tapi lagu "
            "judulnya jadi penghiburan bagi jutaan orang."
        ),
    },
]

SONGS = [
    {
        "title": "Love Me Do",
        "year": 1962,
        "album": "Please Please Me",
        "story": (
            "Single pertama mereka, sederhana dan jujur, dengan "
            "harmonika John Lennon yang khas. Lagu inilah pintu masuk "
            "Beatles ke tangga lagu Inggris."
        ),
    },
    {
        "title": "I Want to Hold Your Hand",
        "year": 1963,
        "album": "Single",
        "story": (
            "Lagu yang menaklukkan Amerika pada awal 1964 dan "
            "memicu gelombang band Inggris di sana. Ditulis John dan "
            "Paul berhadapan di satu piano."
        ),
    },
    {
        "title": "A Hard Day's Night",
        "year": 1964,
        "album": "A Hard Day's Night",
        "story": (
            "Dibuka akor gitar yang sampai sekarang diperdebatkan "
            "musisi, lagu ini merangkum kesibukan gila masa "
            "Beatlemania dengan nada yang tetap ceria."
        ),
    },
    {
        "title": "Help!",
        "year": 1965,
        "album": "Help!",
        "story": (
            "Di balik tempo cepatnya, ini teriakan minta tolong "
            "sungguhan dari John Lennon yang kewalahan oleh "
            "ketenaran. Ia sendiri menyebutnya salah satu lagunya "
            "yang paling jujur."
        ),
    },
    {
        "title": "Yesterday",
        "year": 1965,
        "album": "Help!",
        "story": (
            "Melodinya datang ke Paul McCartney dalam mimpi, sampai "
            "ia sempat takut tanpa sadar meniru lagu orang. Balada "
            "dengan kuartet gesek ini jadi lagu paling banyak "
            "dicover dalam sejarah."
        ),
    },
    {
        "title": "In My Life",
        "year": 1965,
        "album": "Rubber Soul",
        "story": (
            "Lagu kenangan tentang tempat dan orang yang telah "
            "berlalu, ditulis John Lennon di usia 25 tahun. Solo "
            "pianonya direkam dipercepat agar terdengar seperti "
            "harpsichord."
        ),
    },
    {
        "title": "Eleanor Rigby",
        "year": 1966,
        "album": "Revolver",
        "story": (
            "Potret kesepian diiringi oktet gesek, tanpa satu pun "
            "instrumen band. Lagu ini membuktikan lagu pop bisa "
            "sekelam dan seserius sastra."
        ),
    },
    {
        "title": "Yellow Submarine",
        "year": 1966,
        "album": "Revolver",
        "story": (
            "Lagu anak-anak yang dinyanyikan Ringo Starr, lengkap "
            "dengan efek suara pesta dan bunyi-bunyian lucu dari "
            "semua personel. Dua tahun kemudian jadi film animasi."
        ),
    },
    {
        "title": "Strawberry Fields Forever",
        "year": 1967,
        "album": "Single / Magical Mystery Tour",
        "story": (
            "Kenangan masa kecil John Lennon tentang panti asuhan "
            "dekat rumahnya, dibalut bunyi studio yang seperti "
            "mimpi. Dua versi rekaman disambung jadi satu lagu ini."
        ),
    },
    {
        "title": "Penny Lane",
        "year": 1967,
        "album": "Single / Magical Mystery Tour",
        "story": (
            "Pasangan cerah dari Strawberry Fields: Paul McCartney "
            "menggambarkan jalan masa kecilnya di Liverpool dengan "
            "detail yang hidup, ditutup solo trompet piccolo yang "
            "terkenal."
        ),
    },
    {
        "title": "All You Need Is Love",
        "year": 1967,
        "album": "Magical Mystery Tour",
        "story": (
            "Ditulis untuk siaran televisi satelit pertama yang "
            "ditonton ratusan juta orang di seluruh dunia. Pesannya "
            "sederhana dan jadi anthem era bunga."
        ),
    },
    {
        "title": "Hey Jude",
        "year": 1968,
        "album": "Single",
        "story": (
            "Paul McCartney menulisnya untuk menghibur Julian, anak "
            "John Lennon, di masa perceraian orang tuanya. Bagian "
            "penutupnya yang bernyanyi bersama jadi salah satu "
            "momen paling ikonik di musik pop."
        ),
    },
    {
        "title": "While My Guitar Gently Weeps",
        "year": 1968,
        "album": "The Beatles (White Album)",
        "story": (
            "Karya besar George Harrison tentang dunia yang tidak "
            "saling memahami. Solo gitarnya dimainkan sahabatnya, "
            "Eric Clapton, yang diundang khusus ke studio."
        ),
    },
    {
        "title": "Come Together",
        "year": 1969,
        "album": "Abbey Road",
        "story": (
            "Pembuka Abbey Road dengan bass Paul yang mengayun dan "
            "vokal John yang berbisik. Awalnya ditulis sebagai lagu "
            "kampanye untuk Timothy Leary."
        ),
    },
    {
        "title": "Something",
        "year": 1969,
        "album": "Abbey Road",
        "story": (
            "Balada cinta George Harrison yang dipuji Frank Sinatra "
            "sebagai lagu cinta terindah. Bukti Harrison akhirnya "
            "setara Lennon dan McCartney sebagai penulis lagu."
        ),
    },
    {
        "title": "Let It Be",
        "year": 1970,
        "album": "Let It Be",
        "story": (
            "Paul McCartney menulisnya setelah bermimpi bertemu "
            "ibunya yang telah wafat, yang menenangkannya di masa "
            "band sedang retak. Lagu perpisahan yang menenangkan "
            "dunia."
        ),
    },
]


def youtube_url(title):
    query = quote_plus(f"{BAND} {title} official")
    return f"https://www.youtube.com/results?search_query={query}"


def spotify_url(title):
    query = quote_plus(f"{BAND} {title}")
    return f"https://open.spotify.com/search/{query}"
