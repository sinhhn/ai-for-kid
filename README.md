# AI for Kids – Little AI Commander 🌟

> **Tagline:** *AI gợi ý – Con quyết định.*
> Khóa học dạy học sinh (tiểu học → THCS) làm quen & dùng AI, đồng thời rèn **tư duy KHÔNG phụ thuộc AI**.
> Mascot xuyên suốt: **bạn Sao** (ngôi sao nhỏ đi cạnh trẻ, "AI gợi ý – con quyết định").

Đây là tài liệu **BÀN GIAO** — đọc file này đầu tiên khi mở dự án trên máy mới.

---

## 0. Mở dự án thế nào?

- Toàn bộ là **HTML tĩnh, chạy offline** — chỉ cần mở bằng trình duyệt, không cần cài gì.
- **Bắt đầu từ [`index.html`](index.html)** (trang chủ Level 1) — có thanh chuyển sang Level 2 / Level 3.
- Có **giọng đọc tiếng Việt** tự động (Web Speech API của trình duyệt). Nếu có thư mục `audio/` chứa MP3 thì game tự ưu tiên dùng MP3 (xem mục 6).

---

## 1. Triết lý & mô hình sư phạm

- Mục tiêu: trẻ **biết hỏi, kiểm tra, lựa chọn, từ chối, giữ an toàn** — không tin AI tuyệt đối, không ỷ lại.
- Mô hình mỗi khái niệm: **Trải nghiệm → Hiểu → Phán đoán** ("Ồ! → Vì sao? → Kiểm tra").
- Vì vậy **mỗi buổi gồm 2 phần**:
  - 📖 **Bài giảng** (`BaiGiang_*`) = lớp **Hiểu** (Sao giảng kiến thức, slideshow, đọc thành tiếng).
  - 🎮 **Trò chơi** (`TroChoi_*`) = lớp **Phán đoán** (trẻ tự thao tác, quyết định).
- 8 câu thần chú & chi tiết 12 buổi gốc: xem [`AI_for_Kids_Little_AI_Commander_Syllabus_v4.md`](AI_for_Kids_Little_AI_Commander_Syllabus_v4.md).

---

## 2. Kiến trúc 3 cấp độ (đa lứa tuổi)

| Level | Tên | Lứa | Tông giọng / giao diện | Trọng tâm mới |
|---|---|---|---|---|
| 1 | 🌱 Mầm | Lớp 1–2 | Kem/navy/vàng, "con ơi", bấm chọn | AI là công cụ, không phải người |
| 2 | 🌿 Chồi | Lớp 3–5 | Teal/kem, xưng "em", **tự gõ prompt** | Vì sao AI trả lời được; tự viết prompt; AI bịa |
| 3 | 🌳 Ngọn | THCS 6–9 | Tối/cyan **tông teen**, xưng "bạn" | Ảo giác, thiên kiến, liêm chính học thuật |

Khung chi tiết: [`Ra_soat_Khung_Chuong_trinh_Da_cap.md`](Ra_soat_Khung_Chuong_trinh_Da_cap.md) (rà soát + đề xuất) và [`KhungNoiDung_Level2_va_Level3.md`](KhungNoiDung_Level2_va_Level3.md) (đề cương 12 buổi × L2 & L3).

---

## 3. Trạng thái công việc (cập nhật 20/06/2026)

### ✅ Level 1 – Mầm: HOÀN THÀNH
- `index.html` — menu 12 buổi + thanh chuyển level.
- 12 **Bài giảng**: `BaiGiang_Buoi1..12_*.html`
- 12 **Trò chơi**: `TroChoi_Buoi1..12_*.html`
- Đều tự chứa, chạy offline, có Sao + TTS + confetti + responsive.

### 🔄 Level 2 – Chồi: ĐÃ LÀM BÀI "ĐINH", CHƯA ĐỦ 12
Thư mục [`Level2/`](Level2/) (có `index.html` riêng):
- ✅ `BaiGiang_Buoi2_Vi_Sao_AI_Tra_Loi_Duoc.html` — AI học từ dữ liệu & đoán chữ, có mini-demo.
- ✅ `TroChoi_Buoi4_Tu_Viet_Prompt.html` — HS **tự gõ** prompt, máy chấm ⭐ độ rõ + gợi ý.
- ⏳ **Còn lại:** bài đinh **Buổi 6 "AI có thể bịa"**; rồi nhân ra đủ 12 buổi (cả Bài giảng + Trò chơi) theo khung.

### 🔄 Level 3 – Ngọn: ĐÃ LÀM 1 BÀI "ĐINH", CHƯA ĐỦ 12
Thư mục [`Level3/`](Level3/) (có `index.html` riêng):
- ✅ `TroChoi_Buoi3_Bat_Loi_AI.html` — **ảo giác (hallucination)**: phân loại Tin được / Cần kiểm chứng / AI bịa.
- ⏳ **Còn lại:** bài đinh **Buổi 4 "Thiên kiến (bias)"** + **Buổi 7 "Liêm chính học thuật"**; rồi đủ 12 buổi.

### ⏳ Việc treo khác
- **Lồng giọng MP3 xịn (edge-tts)** cho Level 1 — xem mục 6. Đang dùng giọng trình duyệt (ổn để demo).
- **Quyết định chờ user:** sau khi duyệt phong cách 3 bài đinh L2/L3 → có nhân ra đủ 12 buổi mỗi level không.

### 👉 BƯỚC TIẾP THEO khi mở máy mới
1. Mở `index.html`, `Level2/index.html`, `Level3/index.html` xem lại tổng thể.
2. Hỏi user chọn hướng: (a) làm nốt bài đinh L2/L3, (b) nhân đủ 12 buổi mỗi level, (c) lồng giọng MP3.

---

## 4. Quy ước kỹ thuật (để làm tiếp cho nhất quán)

- **Đặt tên file:** `BaiGiang_Buoi<N>_<slug>.html` và `TroChoi_Buoi<N>_<slug>.html`. Level 2/3 nằm trong thư mục con `Level2/`, `Level3/`.
- **Engine chung của game/bài giảng** (lặp trong mỗi file, tự chứa):
  - Mascot Sao vẽ bằng SVG inline (hàm `saoSVG()`). L1/L2 sao vàng-teal; L3 dùng logo 🛰️ tông teen.
  - **TTS:** hàm `ttsSpeak()` dùng `speechSynthesis` (vi-VN, ưu tiên giọng neural/online). Game choice-card còn `playClip()` dò MP3 ở `audio/<kind>-<i>.mp3`, lỗi thì fallback TTS.
  - Confetti canvas, responsive `@media(max-width:560px)`.
- **Các kiểu tương tác đã dùng:** choice-card (bấm 2–3 lựa chọn), builder (ghép câu/truyện/mô tả tranh), journey (6 bước + chứng nhận), free-text (tự gõ prompt + chấm điểm), slideshow (bài giảng).
- **Sinh hàng loạt bài giảng L1:** đã từng dùng script `/tmp/gen_baigiang.py` (lấy `BaiGiang_Buoi1` làm khuôn, thay `SLIDES`/`MANTRA`/`GAME`/tiêu đề). Có thể tái dùng ý tưởng này khi nhân buổi.
- **Câu thần chú chủ đạo, luôn xuất hiện:** *"AI gợi ý – Con quyết định."*

---

## 5. Bộ tài liệu nền (do user cung cấp từ trước)

`Teacher_Guide_12_buoi.docx`, `Student_Workbook_12_bai.docx`, `Parent_Handbook.docx`, `Slide_deck_day_lop.pptx`, `Ke_hoach_Interactive_12_buoi.docx`, `AI_for_Kids_..._Syllabus_v4.md`. Đây là nội dung gốc Level 1 — bám theo khi soạn lời thoại/kiến thức.

---

## 6. Lồng giọng đọc MP3 (tùy chọn, cần internet)

Script: [`tao_giong_noi.py`](tao_giong_noi.py) — dùng `edge-tts` (giọng neural Microsoft, miễn phí).
```bash
pip install edge-tts
python3 tao_giong_noi.py   # tạo thư mục audio/ cạnh file HTML
```
⚠️ **Lưu ý quan trọng còn dang dở:**
- Script hiện **chỉ có dữ liệu của Buổi 7**. Muốn lồng tiếng cả 12 buổi phải thêm `ITEMS` của từng buổi (lấy đúng text trong mảng `ITEMS` của mỗi file game).
- Vì **mọi game ở chung thư mục**, nếu để chung 1 `audio/` sẽ **đè file lên nhau**. Giải pháp: mỗi buổi 1 thư mục con `audio/buoiN/` và sửa đường dẫn `playClip()` trong từng game thành `audio/buoiN/...`.

---

## 7. Phong cách làm việc (assistant ↔ user)

- Trợ lý xưng **"em"**, gọi user là **"anh"**, thân thiện dễ thương, **dùng tiếng Việt**.
- User thích: vừa làm interactive vừa giữ phần giảng kiến thức; chống phụ thuộc AI là kim chỉ nam.

---

## 8. Lưu ý về thư mục

Trên máy cũ có 2 folder trùng tên; **"nhà" chính thức của dự án là folder chứa file README này** (toàn bộ học liệu). Folder kia chỉ có 1 bản syllabus trùng, bỏ qua được.
