# 🚀 Hướng Dẫn Chia Sẻ Ứng Dụng Với Bạn Bè

## ⚠️ Vấn Đề: Localhost không hoạt động cho những người khác

Khi bạn chia sẻ ứng dụng qua public URL, bạn sẽ gặp lỗi:
```
❌ Không thể kết nối đến Backend API
```

Lý do: Frontend cố gắng kết nối tới `localhost:8000` trên máy của người khác, nhưng backend thực tế chạy trên máy của bạn.

---

## ✅ Giải Pháp: Dùng Biến Môi Trường + Public URL

### 1️⃣ Setup Local (Máy của Bạn)

#### Bước 1a: Tạo .env.local cho Frontend

**Thư mục**: `d:\bot_trade\frontend\.env.local`

```
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

#### Bước 1b: Sửa app/page.js

Thay đổi từ URL cứng:
```javascript
// ❌ CỐ (hardcoded)
const response = await axios.post('http://127.0.0.1:8000/analyze', { ... })
```

Sang dùng biến môi trường:
```javascript
// ✅ ĐÚNG (flexible)
const apiUrl = `${process.env.NEXT_PUBLIC_API_URL}/analyze`
const response = await axios.post(apiUrl, { ... })
```

**Status**: ✅ Đã được sửa sẵn!

#### Bước 1c: Sửa Backend CORS

**File**: `backend/main.py`

```python
# ✅ ĐÚNG cho test
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cho phép tất cả
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Status**: ✅ Đã được sửa sẵn!

### 2️⃣ Setup Public (Chia Sẻ Cho Bạn Bè)

Khi bạn muốn chia sẻ công khai, làm theo các bước:

#### Bước 2a: Chạy Cả 2 Server

**Terminal 1 - Backend:**
```powershell
cd d:\bot_trade\backend
python main.py
```

**Terminal 2 - Frontend:**
```powershell
cd d:\bot_trade\frontend
npm run dev
```

#### Bước 2b: Tạo Public URLs

Dùng một trong các công cụ này:
- **Focus on Port View** (built-in VS Code)
- **ngrok**: `ngrok http 8000` và `ngrok http 3000`
- **Cloudflare Tunnel**
- **LocalTunnel**

Bạn sẽ nhận được 2 public URLs:
```
PUBLIC_FRONTEND_URL = https://abc123.focus-view.com
PUBLIC_BACKEND_URL = https://xyz789.focus-view.com
```

#### Bước 2c: Cập Nhật .env.local

**Thay đổi file** `frontend/.env.local`:

```
# ❌ CŨ (cho local testing)
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000

# ✅ MỚI (cho public sharing)
NEXT_PUBLIC_API_URL=https://xyz789.focus-view.com
```

#### Bước 2d: Khởi Động Lại Frontend

```powershell
cd d:\bot_trade\frontend
npm run dev
```

---

## 🎯 Gửi Cho Bạn Bè

Bây giờ bạn chỉ cần gửi **1 link duy nhất**:

```
Hãy mở link này: https://abc123.focus-view.com
```

Vậy là xong! ✅

---

## 📋 Workflow Lengkap

```
┌─────────────────────────────────────────┐
│ 1. Chạy Backend (python main.py)        │
│    ↓                                    │
│ 2. Chạy Frontend (npm run dev)          │
│    ↓                                    │
│ 3. Tạo public URLs (Focus/ngrok)        │
│    ↓                                    │
│ 4. Cập nhật .env.local:                 │
│    NEXT_PUBLIC_API_URL=[public backend] │
│    ↓                                    │
│ 5. Khởi động lại Frontend               │
│    ↓                                    │
│ 6. Gửi [public frontend] cho bạn bè     │
└─────────────────────────────────────────┘
```

---

## 🔒 Bảo Mật

⚠️ **CHÚ Ý**: Cấu hình hiện tại có:
- ✅ CORS cho phép `["*"]` (tất cả nguồn)

Điều này **tốt cho test**, nhưng **không an toàn cho production**.

### Cho Production:
```python
# ✅ AN TOÀN
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://yourdomain.com",
        "https://app.yourdomain.com"
    ],  # Chỉ cho phép tên miền của bạn
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 🧪 Test Ngay

### Local Test (Trước)
```powershell
# Terminal 1
cd backend
python main.py

# Terminal 2
cd frontend
npm run dev

# Browser: http://localhost:3001
```

### Public Test (Sau)
```
# Làm theo bước 2a-2d ở trên
# Browser: https://[PUBLIC_FRONTEND_URL]
```

---

## ❓ Troubleshooting

### Q: Lỗi "Cannot connect to backend" vẫn xảy ra?

**A:** Kiểm tra:
1. ✅ Backend đang chạy (port 8000)
2. ✅ .env.local có `NEXT_PUBLIC_API_URL` đúng
3. ✅ Frontend khởi động lại sau thay đổi .env.local
4. ✅ CORS cho phép `["*"]`

### Q: Public URL không hoạt động?

**A:** Kiểm tra:
1. ✅ NEXT_PUBLIC_API_URL trỏ tới backend public URL
2. ✅ Không có `/analyze` trong NEXT_PUBLIC_API_URL (code sẽ thêm nó)
3. ✅ Public URL chỉ là domain, ví dụ: `https://xyz789.focus-view.com`
4. ✅ Frontend restarted sau thay đổi

### Q: Làm thế nào để chạy 24/7?

**A:** Deploy lên server:
- AWS EC2
- DigitalOcean
- Railway.app
- Render.com

Hoặc chạy trên home server/NAS của bạn.

---

## 📞 Hỗ Trợ

Nếu gặp vấn đề:
1. Kiểm tra backend logs: `python main.py` output
2. Kiểm tra frontend logs: Browser DevTools (F12 → Console)
3. Kiểm tra CORS headers: Browser DevTools (Network tab)

---

**Happy Sharing! 🎉**
