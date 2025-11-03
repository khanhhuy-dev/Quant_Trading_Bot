# ⚡ Quick Start - Google Gemini Migration

## 1️⃣ Lấy API Key (5 phút)

```
Vào: https://aistudio.google.com/app/apikeys
→ Đăng nhập Google
→ Click "Create API Key"
→ Copy API key
```

## 2️⃣ Cập nhật .env

File: `d:\bot_trade\backend\.env`

```properties
GOOGLE_API_KEY=AIzaSy_PASTE_YOUR_KEY_HERE_XYZ
```

## 3️⃣ Chạy Backend

```powershell
cd d:\bot_trade\backend
python main.py
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## 4️⃣ Chạy Frontend (Terminal khác)

```powershell
cd d:\bot_trade\frontend
npm run dev
```

Expected output:
```
> Next.js
localhost:3000
```

## 5️⃣ Truy cập ứng dụng

```
http://localhost:3000
```

## ✅ Test

1. Nhập symbol: `BTCUSDT`
2. Click "Phân tích"
3. Chờ kết quả (30-45 giây)

Nếu thành công sẽ thấy:
- ✅ Logic Bot: Phân tích chỉ báo
- ✅ Vision Bot: Phân tích biểu đồ
- ✅ Kết luận cuối cùng: MUA/BÁN/CHỜ ĐỢI

## ❌ Nếu có lỗi

### "GOOGLE_API_KEY chưa được cấu hình"
→ Kiểm tra `.env` có dòng `GOOGLE_API_KEY=` không?

### "403 Forbidden"
→ API key sai, tạo key mới từ Google AI Studio

### "Timeout"
→ Gemini Vision chậm 20-30s là bình thường

---

**Enjoy free crypto analysis! 🚀💰**
