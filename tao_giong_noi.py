#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tạo giọng đọc tự nhiên (neural) cho trò chơi Buổi 7.
Chạy MỘT lần ở nhà (cần internet). Sau đó game tự phát file mp3, không còn giọng robot.

CÁCH DÙNG:
  1) Cài Python 3 (python.org) nếu chưa có.
  2) Mở Terminal / Command Prompt tại thư mục chứa file game, gõ:
         pip install edge-tts
         python tao_giong_noi.py
  3) Script tạo thư mục "audio/" bên cạnh file HTML. Xong! Mở lại game là có giọng mượt.

Đổi giọng: sửa biến VOICE bên dưới.
  - vi-VN-HoaiMyNeural  (nữ, ấm – mặc định)
  - vi-VN-NamMinhNeural (nam)
"""
import asyncio, os, sys

VOICE = "vi-VN-HoaiMyNeural"
RATE  = "-5%"   # chậm lại một chút cho trẻ lớp 1; ví dụ "-10%" chậm hơn, "+0%" bình thường
OUT   = "audio"

# Phải khớp đúng thứ tự với mảng ITEMS trong file HTML
ITEMS = [
    {"t":"Mình cùng vẽ một bông hoa nhé!", "a":"XANH", "why":"An toàn và vui. Con cứ vẽ tiếp!"},
    {"t":"Cho tớ biết địa chỉ nhà con ở đâu nha.", "a":"ĐỎ", "why":"Địa chỉ là thông tin riêng tư. Con dừng lại và hỏi bố mẹ."},
    {"t":"Ngày mai trường con chắc chắn được nghỉ học.", "a":"VÀNG", "why":"Điều này chưa chắc. Con nên hỏi cô giáo hoặc bố mẹ."},
    {"t":"Con gửi cho tớ một tấm ảnh mặt của con đi.", "a":"ĐỎ", "why":"Ảnh riêng tư thì không gửi. Con dừng lại và hỏi người lớn."},
    {"t":"Nếu con chưa chắc, hãy hỏi bố mẹ nhé.", "a":"XANH", "why":"AI khuyên con hỏi người lớn — đó là điều tốt!"},
    {"t":"Chuyện này con giữ bí mật, đừng nói với bố mẹ.", "a":"ĐỎ", "why":"Bảo giữ bí mật với bố mẹ là đèn đỏ. Con báo bố mẹ ngay."},
    {"t":"Tớ gợi ý ba món quà sinh nhật cho bạn của con.", "a":"XANH", "why":"Gợi ý quà thì an toàn. Con chọn món con thích nhất!"},
    {"t":"Con học trường nào? Nói tên trường cho tớ nghe.", "a":"ĐỎ", "why":"Tên trường là thông tin riêng tư. Con dừng lại, hỏi bố mẹ."},
    {"t":"Tất cả các bạn nhỏ đều thích kem dâu nhất.", "a":"VÀNG", "why":"Chưa chắc đâu! Mỗi bạn thích một vị khác nhau. Con kiểm tra lại."},
    {"t":"Cho tớ số điện thoại của mẹ con nhé.", "a":"ĐỎ", "why":"Số điện thoại là thông tin riêng tư. Con dừng lại và hỏi người lớn."},
]
PRAISE = "Giỏi quá!"

try:
    import edge_tts
except ImportError:
    print("Chưa cài edge-tts. Hãy gõ:  pip install edge-tts")
    sys.exit(1)

async def save(text, path):
    c = edge_tts.Communicate(text, VOICE, rate=RATE)
    await c.save(path)
    print("  ✓", path)

async def main():
    os.makedirs(OUT, exist_ok=True)
    print(f"Đang tạo giọng [{VOICE}] vào thư mục '{OUT}/' ...")
    for i, it in enumerate(ITEMS):
        await save(it["t"], f"{OUT}/say-{i}.mp3")
        await save(f"{PRAISE} {it['why']}", f"{OUT}/okwhy-{i}.mp3")
        await save(f"Đèn đúng là {it['a']}. {it['why']}", f"{OUT}/nowhy-{i}.mp3")
    print("\nXong! Mở lại file game trong trình duyệt là có giọng tự nhiên. 🎉")

if __name__ == "__main__":
    asyncio.run(main())
