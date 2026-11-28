
<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HISTORY ATLAS | Bản đồ lịch sử thế giới</title>

<style>
:root {
    --bg: #101512;
    --panel: #19221d;
    --gold: #c5a46d;
    --cream: #e9dfca;
    --muted: #a9a18f;
    --line: #39443a;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    background: var(--bg);
    color: var(--cream);
    font-family: Georgia, "Times New Roman", serif;
    line-height: 1.7;
}

a {
    text-decoration: none;
    color: inherit;
}

header {
    min-height: 75px;
    padding: 15px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--line);
    background: rgba(16,21,18,.96);
    position: sticky;
    top: 0;
    z-index: 100;
}

.logo {
    color: var(--gold);
    font-size: 23px;
    font-weight: bold;
    letter-spacing: 3px;
}

nav {
    display: flex;
    gap: 25px;
}

nav a {
    font-size: 14px;
    color: var(--muted);
}

nav a:hover {
    color: var(--gold);
}

.hero {
    min-height: 570px;
    padding: 100px 8%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    background:
    linear-gradient(90deg, rgba(10,15,12,.95),
    rgba(10,15,12,.5)),
    url("https://commons.wikimedia.org/wiki/Special:FilePath/Great_Sphinx_of_Giza_-_20080716a.jpg")
    center/cover;
}

.hero small {
    color: var(--gold);
    letter-spacing: 4px;
}

.hero h1 {
    max-width: 750px;
    font-size: clamp(42px, 7vw, 75px);
    line-height: 1.15;
    margin: 25px 0;
}

.hero p {
    max-width: 600px;
    color: #d0c8b7;
    font-size: 17px;
}

.btn {
    display: inline-block;
    margin-top: 30px;
    padding: 12px 25px;
    border: 1px solid var(--gold);
    color: var(--gold);
    width: fit-content;
    transition: .3s;
}

.btn:hover {
    background: var(--gold);
    color: var(--bg);
}

section {
    padding: 75px 8%;
}

.section-title {
    color: var(--gold);
    font-size: 32px;
    margin-bottom: 12px;
}

.section-desc {
    color: var(--muted);
    margin-bottom: 35px;
}

.periods {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(220px,1fr));
    gap: 20px;
}

.period {
    background: var(--panel);
    border: 1px solid var(--line);
    padding: 25px;
    transition: .3s;
    cursor: pointer;
}

.period:hover {
    transform: translateY(-5px);
    border-color: var(--gold);
}

.period span {
    color: var(--gold);
    font-size: 13px;
}

.period h3 {
    font-size: 23px;
    margin: 12px 0;
}

.period p {
    color: var(--muted);
    font-size: 14px;
}

.search-area {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 25px;
}

input, select {
    padding: 13px;
    background: var(--panel);
    color: var(--cream);
    border: 1px solid var(--line);
    font-family: inherit;
    font-size: 15px;
}

input {
    flex: 1;
    min-width: 200px;
}

select {
    min-width: 180px;
}

.events {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(260px,1fr));
    gap: 25px;
}

.event {
    background: var(--panel);
    border: 1px solid var(--line);
    overflow: hidden;
    transition: .3s;
}

.event:hover {
    border-color: var(--gold);
    transform: translateY(-4px);
}

.event img {
    width: 100%;
    height: 200px;
    object-fit: cover;
    background: #333a32;
}

.event-content {
    padding: 22px;
}

.event-content small {
    color: var(--gold);
}

.event-content h3 {
    margin: 8px 0;
    font-size: 23px;
}

.event-content p {
    color: var(--muted);
    font-size: 14px;
}

.read-more {
    display: inline-block;
    margin-top: 15px;
    color: var(--gold);
    cursor: pointer;
    background: none;
    border: none;
    font-family: inherit;
    font-size: 15px;
}

.map-box {
    background: #202820;
    padding: 25px;
    border: 1px solid var(--line);
    text-align: center;
}

.map-box svg {
    width: 100%;
    max-height: 400px;
}

.map-label {
    fill: #e9dfca;
    font-size: 14px;
}

.map-note {
    color: var(--muted);
    font-size: 13px;
    margin-top: 10px;
}

.topics {
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(220px,1fr));
    gap: 18px;
}

.topic {
    padding: 25px;
    background: var(--panel);
    border-left: 3px solid var(--gold);
}

.topic h3 {
    color: var(--gold);
    margin-bottom: 10px;
}

.topic p {
    color: var(--muted);
    font-size: 14px;
}

footer {
    border-top: 1px solid var(--line);
    padding: 35px 8%;
    text-align: center;
    color: var(--muted);
}

.modal {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,.85);
    z-index: 200;
    padding: 30px 15px;
    overflow-y: auto;
}

.modal-content {
    max-width: 800px;
    margin: 30px auto;
    padding: 35px;
    background: var(--panel);
    border: 1px solid var(--gold);
    position: relative;
}

.modal-content h2 {
    color: var(--gold);
    font-size: 30px;
    margin-bottom: 15px;
}

.modal-content h3 {
    color: var(--gold);
    margin: 20px 0 5px;
}

.modal-content p {
    color: #d0c8b7;
    margin-bottom: 12px;
}

.close {
    position: absolute;
    top: 12px;
    right: 20px;
    font-size: 30px;
    color: var(--gold);
    cursor: pointer;
    background: none;
    border: none;
}

@media(max-width:700px) {
    header {
        flex-direction: column;
        gap: 12px;
    }

    nav {
        gap: 12px;
        flex-wrap: wrap;
        justify-content: center;
    }

    nav a {
        font-size: 12px;
    }

    section {
        padding: 50px 6%;
    }

    .hero {
        padding: 75px 7%;
    }
}
</style>
</head>

<body>

<header>
    <div class="logo">HISTORY ATLAS</div>
    <nav>
        <a href="#home">Trang chủ</a>
        <a href="#periods">Thời kỳ</a>
        <a href="#events">Sự kiện</a>
        <a href="#map">Bản đồ</a>
        <a href="#culture">Văn hóa</a>
    </nav>
</header>

<!-- TRANG CHỦ -->
<div class="hero" id="home">
    <small>EXPLORE THE PAST • UNDERSTAND THE PRESENT</small>
    <h1>Hành trình khám phá lịch sử nhân loại</h1>
    <p>
        Từ những nền văn minh đầu tiên đến các cuộc chiến
        tranh thế giới. Khám phá các quốc gia, đế chế,
        nền văn hóa, vũ khí và những biến động chính trị
        đã định hình thế giới.
    </p>
    <a class="btn" href="#periods">BẮT ĐẦU KHÁM PHÁ →</a>
</div>

<!-- THỜI KỲ -->
<section id="periods">
    <h2 class="section-title">Các thời kỳ lịch sử</h2>
    <p class="section-desc">
        Chọn một thời kỳ để khám phá những sự kiện quan trọng.
    </p>

    <div class="periods" id="periodList"></div>
</section>

<!-- SỰ KIỆN -->
<section id="events">
    <h2 class="section-title">Biên niên sử thế giới</h2>
    <p class="section-desc">
        Những sự kiện và bước ngoặt quan trọng trong lịch sử.
    </p>

    <div class="search-area">
        <input
            id="search"
            type="text"
            placeholder="Tìm kiếm sự kiện, quốc gia, chiến tranh..."
        >

        <select id="filter">
            <option value="all">Tất cả thời kỳ</option>
            <option value="ancient">Cổ đại</option>
            <option value="medieval">Trung đại</option>
            <option value="modern">Cận đại</option>
            <option value="contemporary">Hiện đại</option>
        </select>
    </div>

    <div class="events" id="eventList"></div>
</section>

<!-- BẢN ĐỒ -->
<section id="map">
    <h2 class="section-title">Bản đồ lịch sử</h2>
    <p class="section-desc">
        Sơ đồ minh họa một số trung tâm văn minh cổ đại.
    </p>

    <div class="map-box">
        <svg viewBox="0 0 800 400" role="img"
             aria-label="Sơ đồ minh họa các trung tâm văn minh cổ đại">

            <rect width="800" height="400" fill="#26362d"/>

            <path d="M70 90 L180 45 L250 90 L220 170
            L160 205 L80 160 Z"
            fill="#8a8b63" opacity=".8"/>

            <path d="M280 100 L400 65 L500 115
            L470 210 L370 230 L290 175 Z"
            fill="#a18a5c" opacity=".8"/>

            <path d="M520 75 L700 65 L750 145
            L690 210 L570 175 Z"
            fill="#8a8b63" opacity=".8"/>

            <path d="M300 250 L420 230 L480 330
            L390 365 L300 315 Z"
            fill="#9c875c" opacity=".8"/>

            <circle cx="350" cy="150" r="7" fill="#e9c77c"/>
            <text x="360" y="145" class="map-label">Lưỡng Hà</text>

            <circle cx="260" cy="230" r="7" fill="#e9c77c"/>
            <text x="270" y="225" class="map-label">Ai Cập</text>

            <circle cx="570" cy="150" r="7" fill="#e9c77c"/>
            <text x="580" y="145" class="map-label">Ấn Độ</text>

            <circle cx="680" cy="125" r="7" fill="#e9c77c"/>
            <text x="690" y="120" class="map-label">Trung Hoa</text>

            <circle cx="390" cy="290" r="7" fill="#e9c77c"/>
            <text x="400" y="285" class="map-label">Châu Phi</text>

        </svg>

        <p class="map-note">
            Đây là hình minh họa khái quát, không phải bản đồ
            biên giới hay lãnh thổ chính xác theo lịch sử.
        </p>
    </div>
</section>

<!-- CHỦ ĐỀ LỊCH SỬ -->
<section id="culture">
    <h2 class="section-title">Khám phá lịch sử qua nhiều góc nhìn</h2>
    <p class="section-desc">
        Lịch sử không chỉ là những vị vua và cuộc chiến.
        Đó còn là câu chuyện của con người và xã hội.
    </p>

    <div class="topics">

        <div class="topic">
            <h3>⚔ Quân sự và vũ khí</h3>
            <p>
                Tìm hiểu kiếm, cung, giáo, giáp, súng,
                pháo binh, xe tăng, máy bay và chiến thuật
                quân sự qua các thời đại.
            </p>
        </div>

        <div class="topic">
            <h3>👑 Chính trị và quyền lực</h3>
            <p>
                Các triều đại, hoàng đế, thể chế chính trị,
                liên minh, ngoại giao, cách mạng và sự
                hình thành quốc gia.
            </p>
        </div>

        <div class="topic">
            <h3>🏛 Đời sống xã hội</h3>
            <p>
                Nhà ở, trang phục, thực phẩm, thương mại,
                giáo dục, nghề nghiệp và đời sống của
                người dân bình thường.
            </p>
        </div>

        <div class="topic">
            <h3>🎨 Nghệ thuật và văn hóa</h3>
            <p>
                Kiến trúc, hội họa, điêu khắc, văn học,
                tôn giáo, triết học và các thành tựu
                văn minh.
            </p>
        </div>

        <div class="topic">
            <h3>🔥 Chiến tranh và xung đột</h3>
            <p>
                Nguyên nhân, diễn biến, lực lượng tham chiến,
                chiến thuật, kết quả và hậu quả chính trị,
                kinh tế, xã hội.
            </p>
        </div>

        <div class="topic">
            <h3>🌍 Quốc gia và đế chế</h3>
            <p>
                Sự ra đời, phát triển, mở rộng lãnh thổ,
                suy yếu và sụp đổ của các đế chế lớn.
            </p>
        </div>

    </div>
</section>

<footer>
    <h3 class="logo">HISTORY ATLAS</h3>
    <p>Khám phá quá khứ – Hiểu rõ thế giới.</p>
    <p>Website lịch sử phục vụ mục đích giáo dục và nghiên cứu.</p>
</footer>

<!-- CỬA SỔ CHI TIẾT -->
<div class="modal" id="modal">
    <div class="modal-content">
        <button class="close" onclick="closeModal()">×</button>
        <div id="modalBody"></div>
    </div>
</div>

<script>

// ================================
// DỮ LIỆU CÁC THỜI KỲ
// ================================

const periods = [
    {
        id: "ancient",
        name: "Thời cổ đại",
        date: "3500 TCN – 476 SCN",
        desc: "Ai Cập, Lưỡng Hà, Hy Lạp, La Mã, Ấn Độ và Trung Hoa."
    },
    {
        id: "medieval",
        name: "Thời trung đại",
        date: "476 – 1500",
        desc: "Phong kiến, các vương quốc, đế chế và chiến tranh tôn giáo."
    },
    {
        id: "modern",
        name: "Thời cận đại",
        date: "1500 – 1914",
        desc: "Phục hưng, khám phá địa lý, cách mạng và chủ nghĩa đế quốc."
    },
    {
        id: "contemporary",
        name: "Thời hiện đại",
        date: "1914 – nay",
        desc: "Hai cuộc chiến tranh thế giới, Chiến tranh Lạnh và toàn cầu hóa."
    }
];

// ================================
// DỮ LIỆU SỰ KIỆN
// ================================

const events = [
    {
        title: "Nền văn minh Ai Cập cổ đại",
        year: "Khoảng 3100 TCN",
        period: "ancient",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/Great_Sphinx_of_Giza_-_20080716a.jpg",
        desc: "Sự hình thành nhà nước Ai Cập thống nhất và nền văn minh bên sông Nile.",
        politics: "Ai Cập phát triển dưới chế độ quân chủ tập quyền, đứng đầu là Pharaoh. Quyền lực chính trị và tôn giáo gắn kết chặt chẽ.",
        life: "Xã hội gồm Pharaoh, tầng lớp tư tế, quan lại, thợ thủ công, nông dân và nô lệ. Nông nghiệp phụ thuộc vào chu kỳ lũ sông Nile.",
        weapons: "Cung tên, giáo, rìu chiến, dao găm và xe chiến xa là những phương tiện quân sự quan trọng.",
        art: "Kim tự tháp, tượng nhân sư, tranh tường, chữ tượng hình và các công trình đền thờ.",
        war: "Ai Cập có những cuộc xung đột với Nubia, người Hittite và các thế lực ở Tây Á."
    },
    {
        title: "Hy Lạp cổ đại",
        year: "Khoảng 800–146 TCN",
        period: "ancient",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/Parthenon_from_west.jpg",
        desc: "Sự phát triển của các thành bang, triết học, nghệ thuật và dân chủ.",
        politics: "Hy Lạp gồm nhiều thành bang độc lập. Athens nổi bật với nền dân chủ trực tiếp dành cho công dân nam tự do; Sparta theo mô hình quân sự.",
        life: "Người dân sinh sống bằng nông nghiệp, thương mại, hàng hải và thủ công nghiệp.",
        weapons: "Hoplon, giáo dài, kiếm ngắn và đội hình phalanx.",
        art: "Đền Parthenon, điêu khắc cổ điển, kịch nghệ và triết học.",
        war: "Chiến tranh Ba Tư và chiến tranh Peloponnesus là những xung đột lớn."
    },
    {
        title: "Đế chế La Mã",
        year: "27 TCN – 476 SCN",
        period: "ancient",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/Colosseum_in_Rome,_Italy_-_April_2007.jpg",
        desc: "Một trong những đế chế có ảnh hưởng lớn nhất lịch sử châu Âu.",
        politics: "La Mã chuyển từ cộng hòa sang đế chế. Hoàng đế nắm quyền lực tối cao.",
        life: "Thành phố phát triển với đường sá, nhà tắm công cộng, chợ, đấu trường và hệ thống cấp nước.",
        weapons: "Gladius, pilum, khiên scutum, máy bắn đá và các công trình công thành.",
        art: "Kiến trúc mái vòm, tượng chân dung, tranh khảm và đấu trường Colosseum.",
        war: "Chiến tranh Punic, các cuộc chinh phạt Gaul và xung đột với những bộ tộc Germanic."
    },
    {
        title: "Đế chế Mông Cổ",
        year: "1206–1368",
        period: "medieval",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/Mongol_Empire_map.gif",
        desc: "Đế chế lục địa lớn nhất trong lịch sử hình thành từ các cuộc chinh phạt của người Mông Cổ.",
        politics: "Thành Cát Tư Hãn thống nhất các bộ lạc Mông Cổ năm 1206. Đế chế sau đó phân chia thành nhiều hãn quốc.",
        life: "Đời sống du mục gắn với chăn nuôi, cưỡi ngựa và hoạt động thương mại trên các tuyến đường Á-Âu.",
        weapons: "Cung composite, kiếm, giáo, giáp da và chiến thuật kỵ binh cơ động.",
        art: "Nghệ thuật du mục, thủ công kim loại, thảm và sự giao lưu văn hóa giữa Đông và Tây.",
        war: "Các cuộc chinh phạt Trung Á, Trung Quốc, Ba Tư và Đông Âu."
    },
    {
        title: "Thời kỳ Phục hưng",
        year: "Khoảng thế kỷ XIV–XVI",
        period: "modern",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg",
        desc: "Phong trào phục hưng nghệ thuật, khoa học và tư tưởng tại châu Âu.",
        politics: "Các thành bang và vương triều châu Âu cạnh tranh về quyền lực, thương mại và ảnh hưởng.",
        life: "Đô thị và tầng lớp thương nhân phát triển, đặc biệt tại Italy.",
        weapons: "Súng hỏa mai và pháo binh dần thay đổi chiến tranh châu Âu.",
        art: "Leonardo da Vinci, Michelangelo, Raphael và sự phát triển của phối cảnh trong hội họa.",
        war: "Các cuộc chiến tranh Italy và xung đột giữa các cường quốc châu Âu."
    },
    {
        title: "Chiến tranh thế giới thứ nhất",
        year: "1914–1918",
        period: "contemporary",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/World_War_I_soldiers_in_trenches.jpg",
        desc: "Cuộc chiến toàn cầu làm thay đổi trật tự chính trị châu Âu và thế giới.",
        politics: "Các cường quốc hình thành hai khối liên minh chính: phe Hiệp ước và phe Liên minh Trung tâm.",
        life: "Kinh tế chuyển sang phục vụ chiến tranh. Người dân chịu ảnh hưởng của thiếu lương thực, thương vong và khủng hoảng.",
        weapons: "Súng máy, pháo hạng nặng, xe tăng, máy bay, tàu ngầm và vũ khí hóa học.",
        art: "Chủ nghĩa hiện đại, Dada và nhiều tác phẩm nghệ thuật phản ánh sự tàn khốc của chiến tranh.",
        war: "Các mặt trận phía Tây, phía Đông, Gallipoli và nhiều chiến dịch trên biển."
    },
    {
        title: "Chiến tranh thế giới thứ hai",
        year: "1939–1945",
        period: "contemporary",
        image: "https://commons.wikimedia.org/wiki/Special:FilePath/Yalta_conference_(Churchill,_Roosevelt,_Stalin)_(B%26W).jpg",
        desc: "Cuộc chiến lớn nhất lịch sử hiện đại, dẫn đến sự hình thành trật tự thế giới mới.",
        politics: "Hai phe chính là phe Đồng minh và phe Trục. Sau chiến tranh, Mỹ và Liên Xô trở thành hai siêu cường.",
        life: "Người dân trải qua sơ tán, thiếu thốn, chiếm đóng, nạn diệt chủng và huy động toàn xã hội cho chiến tranh.",
        weapons: "Xe tăng, máy bay ném bom, tàu sân bay, radar, tên lửa và bom nguyên tử.",
        art: "Điện ảnh, nhiếp ảnh, áp phích tuyên truyền và văn học chiến tranh phát triển mạnh.",
        war: "Các mặt trận châu Âu, Bắc Phi, Thái Bình Dương và chiến dịch tại Đông Á."
    }
];

// ================================
// HIỂN THỊ THỜI KỲ
// ================================

const periodList = document.getElementById("periodList");

periods.forEach(p => {
    periodList.innerHTML += `
        <div class="period" onclick="selectPeriod('${p.id}')">
            <span>${p.date}</span>
            <h3>${p.name}</h3>
            <p>${p.desc}</p>
        </div>
    `;
});

// ================================
// HIỂN THỊ SỰ KIỆN
// ================================

function renderEvents() {
    const search = document.getElementById("search").value.toLowerCase();
    const filter = document.getElementById("filter").value;

    const list = events.filter(e => {
        const matchText =
            (e.title + e.year + e.desc + e.politics)
            .toLowerCase().includes(search);

        const matchPeriod =
            filter === "all" || e.period === filter;

        return matchText && matchPeriod;
    });

    const container = document.getElementById("eventList");

    if (list.length === 0) {
        container.innerHTML = "<p>Không tìm thấy sự kiện phù hợp.</p>";
        return;
    }

    container.innerHTML = list.map(e => `
        <article class="event">
            <img src="${e.image}" alt="${e.title}"
                 onerror="this.style.display='none'">
            <div class="event-content">
                <small>${e.year}</small>
                <h3>${e.title}</h3>
                <p>${e.desc}</p>
                <button class="read-more"
                    onclick="showDetail('${e.title}')">
                    Khám phá chi tiết →
                </button>
            </div>
        </article>
    `).join("");
}

document.getElementById("search")
    .addEventListener("input", renderEvents);

document.getElementById("filter")
    .addEventListener("change", renderEvents);

// ================================
// LỌC THEO THỜI KỲ
// ================================

function selectPeriod(id) {
    document.getElementById("filter").value = id;
    renderEvents();
    document.getElementById("events")
        .scrollIntoView({behavior: "smooth"});
}

// ================================
// HIỂN THỊ CHI TIẾT
// ================================

function showDetail(title) {
    const e = events.find(item => item.title === title);

    if (!e) return;

    document.getElementById("modalBody").innerHTML = `
        <h2>${e.title}</h2>
        <p><strong>Thời gian:</strong> ${e.year}</p>
        <p>${e.desc}</p>

        <h3>👑 Tình hình chính trị</h3>
        <p>${e.politics}</p>

        <h3>🏠 Đời sống xã hội</h3>
        <p>${e.life}</p>

        <h3>⚔ Quân sự và vũ khí</h3>
        <p>${e.weapons}</p>

        <h3>🎨 Nghệ thuật và văn hóa</h3>
        <p>${e.art}</p>

        <h3>🔥 Chiến tranh và xung đột</h3>
        <p>${e.war}</p>
    `;

    document.getElementById("modal").style.display = "block";
}

function closeModal() {
    document.getElementById("modal").style.display = "none";
}

document.getElementById("modal").addEventListener("click", e => {
    if (e.target.id === "modal") closeModal();
});

document.addEventListener("keydown", e => {
    if (e.key === "Escape") closeModal();
});

// Khởi chạy
renderEvents();

</script>

</body>
</html>
