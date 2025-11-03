# Crypto Analyzer - AI Hybrid Analysis

Hệ thống phân tích crypto sử dụng kiến trúc hybrid với Logic Bot (phân tích chỉ báo kỹ thuật) và Vision Bot (phân tích biểu đồ bằng AI).

## 🏗️ Kiến trúc

### Backend (Python + FastAPI)
- **Bước 1**: Lấy dữ liệu nến từ Binance (D1, H4, M15)
- **Bước 2**: Phân tích song song:
  - **Logic Bot**: Tính toán chỉ báo (EMA, MACD, RSI) bằng pandas-ta
  - **Vision Bot**: Tạo biểu đồ và phân tích bằng GPT-4 Vision
- **Bước 3**: Tổng hợp kết quả bằng AI Synthesizer

### Frontend (Next.js 14 + Tailwind CSS)
- Giao diện đơn giản, thân thiện
- Hiển thị kết quả phân tích trực quan
- Real-time loading state

## 📦 Cài đặt

### Backend

```bash
cd backend

# Cài đặt dependencies
pip install -r requirements.txt

# Cấu hình API Key
# Sửa file .env và thêm OPENAI_API_KEY của bạn

# Chạy server
python main.py
# Hoặc: uvicorn main:app --reload
```

Backend sẽ chạy tại: http://127.0.0.1:8000

### Frontend

```bash
cd frontend

# Cài đặt dependencies
npm install

# Chạy development server
npm run dev
```

Frontend sẽ chạy tại: http://localhost:3000

## 🔑 Cấu hình

### Backend (.env)
```
OPENAI_API_KEY=your_openai_api_key_here
```

Lấy API key tại: https://platform.openai.com/api-keys

## 🚀 Sử dụng

1. Khởi động Backend: `python backend/main.py`
2. Khởi động Frontend: `npm run dev` (trong thư mục frontend)
3. Truy cập: http://localhost:3000
4. Nhập mã crypto (ví dụ: BTCUSDT) và nhấn "Phân tích ngay"
5. Đợi 10-15 giây để AI phân tích
6. Xem kết quả chi tiết

## 📊 Chỉ báo phân tích

### Logic Bot
- **D1**: EMA(200) - Xu hướng dài hạn
- **H4**: MACD(12,26,9) - Xu hướng trung hạn
- **M15**: RSI(14) - Tín hiệu entry

### Vision Bot
- Phân tích mẫu hình nến
- Nhận diện xu hướng
- Xác định vùng hỗ trợ/kháng cự
- Đánh giá momentum

## ⚠️ Lưu ý

- Đây chỉ là công cụ hỗ trợ phân tích, KHÔNG phải lời khuyên đầu tư
- Luôn tự nghiên cứu và có kế hoạch quản lý rủi ro
- Các API (OpenAI, Binance) có giới hạn rate limit
- Chi phí API Vision có thể cao, cân nhắc sử dụng

## 📁 Cấu trúc dự án

```
bot_trade/
├── backend/
│   ├── main.py              # FastAPI app chính
│   ├── requirements.txt     # Python dependencies
│   ├── .env                 # API keys
│   ├── services/
│   │   ├── binance_client.py    # Lấy dữ liệu Binance
│   │   ├── logic_analyzer.py    # Logic Bot
│   │   ├── vision_analyzer.py   # Vision Bot
│   │   └── synthesizer.py       # AI Synthesizer
│   └── utils/
│       └── chart_generator.py   # Tạo biểu đồ
└── frontend/
    ├── app/
    │   ├── layout.js        # Layout chính
    │   ├── page.js          # Trang chủ
    │   └── globals.css      # Tailwind CSS
    ├── package.json
    ├── tailwind.config.js
    └── next.config.js
```

## 🛠️ Technology Stack

**Backend:**
- FastAPI - Web framework
- pandas-ta - Technical analysis
- matplotlib - Chart generation
- OpenAI GPT-4o - AI Vision
- httpx - Async HTTP client

**Frontend:**
- Next.js 14 - React framework
- Tailwind CSS - Styling
- Axios - HTTP client

## 📝 License

MIT License - Free to use and modify
