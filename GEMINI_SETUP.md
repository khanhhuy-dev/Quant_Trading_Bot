# Hướng dẫn cấu hình Google Gemini API

Bot crypto đã được chuyển sang dùng Google Gemini API (miễn phí) thay vì OpenAI.

## 📋 Các bước lấy Gemini API Key

### 1. Truy cập Google AI Studio
- Mở trình duyệt và truy cập: **https://aistudio.google.com/app/apikeys**
- Đăng nhập bằng tài khoản Google của bạn

### 2. Tạo API Key mới
- Click nút **"Create API Key"** hoặc **"Get API Key"**
- Chọn **"Create new secret key in new project"** (nếu chưa có project)
- Google sẽ tự động tạo project và API key cho bạn

### 3. Copy API Key
- API Key sẽ được hiển thị trên màn hình
- Click để copy hoặc lấy từ danh sách API keys

### 4. Cập nhật file `.env`
- Mở file: `/backend/.env`
- Tìm dòng: `GOOGLE_API_KEY=`
- Dán API key vừa lấy được:
  ```
  GOOGLE_API_KEY=AIzaSy...XYZ (API key của bạn)
  ```

## ✅ Kiểm tra cấu hình

Sau khi cập nhật `.env`, bạn có thể kiểm tra bằng cách:

```bash
# Chạy backend
cd backend
python main.py
```

Backend sẽ:
1. Đọc GOOGLE_API_KEY từ `.env`
2. Khởi tạo Gemini client
3. Chạy sẵn sàng trên port 8000

Nếu thấy lỗi `ERROR: GOOGLE_API_KEY chưa được cấu hình`, hãy kiểm tra lại file `.env`.

## 🔄 Quá trình phân tích

Khi bạn gửi request phân tích (ví dụ: BTCUSDT):

1. **Lấy dữ liệu Binance** → Không tốn tiền (dùng API miễn phí của Binance)
2. **Logic Bot** → Tính toán các chỉ báo (EMA, MACD, RSI) → Không tốn tiền
3. **Vision Bot** → Dùng Gemini Vision API để phân tích 3 biểu đồ → Miễn phí (free tier)
4. **Synthesizer** → Dùng Gemini Text API để tổng hợp kết luận → Miễn phí (free tier)

## 💰 Chi phí

- **OpenAI API** (cũ): Tốn tiền cho mỗi request (đặc biệt Vision)
- **Google Gemini API** (mới): **HOÀN TOÀN MIỄN PHÍ** cho free tier
  - Giới hạn: 60 requests/phút (đủ cho phát triển)
  - Không cần thẻ tín dụng
  - Sử dụng không giới hạn

## 🆘 Xử lý sự cố

### Lỗi: "GOOGLE_API_KEY chưa được cấu hình"
- Kiểm tra file `.env` có dòng `GOOGLE_API_KEY=YOUR_KEY`?
- API key phải là giá trị thực, không phải placeholder

### Lỗi: "403 - Forbidden" từ Gemini API
- API key có thể sai hoặc hết hạn
- Tạo API key mới từ Google AI Studio

### Chậm khi phân tích ảnh
- Gemini Vision có thể mất vài giây để xử lý 3 ảnh
- Điều này là bình thường

## 📚 Tài liệu thêm
- Google Generative AI: https://ai.google.dev/
- Python SDK: https://github.com/google/generative-ai-python

---

**Chúc bạn phân tích thành công! 🚀**
