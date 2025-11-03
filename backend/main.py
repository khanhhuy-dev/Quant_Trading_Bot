from fastapi import FastAPI, HTTPException
from starlette.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import asyncio
import os
from typing import Dict

from services.binance_client import get_klines, SymbolNotFoundError
from services.logic_analyzer import analyze_logic
from services.vision_analyzer import analyze_vision
from services.synthesizer import get_final_conclusion, get_current_price

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)

# Khởi tạo FastAPI app
app = FastAPI(
    title="Crypto Analysis API",
    description="Hệ thống phân tích crypto hybrid với Logic Bot và Vision Bot",
    version="1.0.0"
)

# Cấu hình CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cho phép tất cả các nguồn (cho test). Để production: ["https://yourdomain.com"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic model cho request
class AnalyzeRequest(BaseModel):
    symbol: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "symbol": "BTCUSDT"
            }
        }


# Pydantic model cho response
class AnalyzeResponse(BaseModel):
    symbol: str
    final_signal: str  # LONG LIMIT, LONG MARKET, SHORT LIMIT, SHORT MARKET, CHỜ ĐỢI
    conclusion: str
    consensus: bool
    entry_price: float
    stop_loss: float
    take_profit: float
    logic_analysis: Dict
    vision_analysis: str
    charts: Dict  # Base64 encoded chart images


@app.get("/")
async def root():
    """Endpoint kiểm tra health"""
    return {
        "status": "online",
        "message": "Crypto Analysis API đang hoạt động",
        "version": "1.0.0"
    }


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_crypto(request: AnalyzeRequest):
    """
    Endpoint chính để phân tích crypto
    
    Quy trình 3 bước:
    1. Lấy dữ liệu từ Binance (D1, H4, M15)
    2. Chạy song song Logic Bot và Vision Bot
    3. Tổng hợp kết quả bằng AI Synthesizer
    """
    
    symbol = request.symbol.upper()
    
    try:
        # BƯỚC 1: Lấy dữ liệu từ Binance (song song)
        print(f"[1/3] Đang lấy dữ liệu từ Binance cho {symbol}...")
        
        data_d1, data_h4, data_h1, data_m30, data_m15 = await asyncio.gather(
            get_klines(symbol, "1d", limit=200),   # D1: Cần 200 nến để tính EMA200
            get_klines(symbol, "4h", limit=100),   # H4
            get_klines(symbol, "1h", limit=100),   # H1 (mới)
            get_klines(symbol, "30m", limit=100),  # M30 (mới)
            get_klines(symbol, "15m", limit=100),  # M15
            return_exceptions=True
        )
        
        # Kiểm tra lỗi
        for i, data in enumerate([data_d1, data_h4, data_h1, data_m30, data_m15]):
            if isinstance(data, Exception):
                # Kiểm tra nếu là lỗi symbol không tồn tại
                if isinstance(data, SymbolNotFoundError):
                    raise HTTPException(
                        status_code=404,
                        detail=f"Không tồn tại token '{symbol}' trên Binance. Vui lòng kiểm tra lại tên token."
                    )
                # Các lỗi khác
                raise HTTPException(
                    status_code=400,
                    detail=f"Không thể lấy dữ liệu từ Binance: {str(data)}"
                )
        
        print(f"✓ Đã lấy được dữ liệu: D1({len(data_d1)} nến), H4({len(data_h4)} nến), H1({len(data_h1)} nến), M30({len(data_m30)} nến), M15({len(data_m15)} nến)")
        
        # BƯỚC 2: Chạy song song Logic Bot và Vision Bot
        print(f"[2/3] Đang phân tích song parallel (Logic Bot + Vision Bot)...")
        
        # Gọi analyze_logic (async)
        logic_result = await analyze_logic(data_d1, data_h4, data_h1, data_m30, data_m15)
        
        # Gọi analyze_vision (không async) trong thread pool
        vision_result = await asyncio.to_thread(
            analyze_vision, symbol, data_d1, data_h4, data_h1, data_m30, data_m15
        )
        
        print(f"✓ Logic Bot: {logic_result['signal_M15']}")
        print(f"✓ Vision Bot: Hoàn thành phân tích")
        
        # Log vùng entry tối ưu
        if logic_result.get('optimal_long_entry'):
            print(f"  → Vùng LONG tối ưu: {logic_result['optimal_long_entry']}")
        if logic_result.get('optimal_short_entry'):
            print(f"  → Vùng SHORT tối ưu: {logic_result['optimal_short_entry']}")
        
        # BƯỚC 3: Tổng hợp kết quả
        print(f"[3/3] Đang tổng hợp kết quả cuối cùng...")
        
        # Lấy giá hiện tại
        current_price = await get_current_price(symbol)
        print(f"✓ Giá hiện tại: {current_price}")
        
        final_result = await asyncio.to_thread(
            get_final_conclusion, logic_result, vision_result, current_price
        )
        
        print(f"✓ Kết luận cuối cùng: {final_result['final_signal']}")
        print(f"  → Entry: {final_result.get('entry_price', 0)}")
        print(f"  → Stop Loss: {final_result.get('stop_loss', 0)} (-3%)")
        print(f"  → Take Profit: {final_result.get('take_profit', 0)} (+5%)")
        
        # Tạo biểu đồ M15 với entry/SL/TP
        from utils.chart_generator import create_chart_image
        import base64
        
        chart_m15_with_levels = create_chart_image(
            data_m15, 
            symbol, 
            "M15",
            entry_price=final_result.get('entry_price'),
            stop_loss=final_result.get('stop_loss'),
            take_profit=final_result.get('take_profit')
        )
        
        # Encode biểu đồ thành base64
        with open(chart_m15_with_levels, "rb") as image_file:
            chart_base64 = base64.b64encode(image_file.read()).decode('utf-8')
        
        # Xóa file tạm
        import os as os_module
        try:
            os_module.remove(chart_m15_with_levels)
        except:
            pass
        
        # Trả về kết quả
        return AnalyzeResponse(
            symbol=symbol,
            final_signal=final_result["final_signal"],
            conclusion=final_result["conclusion"],
            consensus=final_result["consensus"],
            entry_price=final_result.get("entry_price", current_price),
            stop_loss=final_result.get("stop_loss", 0),
            take_profit=final_result.get("take_profit", 0),
            logic_analysis=logic_result,
            vision_analysis=vision_result.get("analysis", "") if isinstance(vision_result, dict) else vision_result,
            charts={
                "M15": f"data:image/png;base64,{chart_base64}"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"✗ Lỗi không xác định: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Đã xảy ra lỗi: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
