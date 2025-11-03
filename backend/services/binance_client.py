import httpx
import pandas as pd
from typing import List, Dict


class SymbolNotFoundError(Exception):
    """Custom exception for when a symbol doesn't exist on Binance"""
    pass


async def get_klines(symbol: str, interval: str, limit: int = 100) -> pd.DataFrame:
    """
    Lấy dữ liệu nến từ Binance API
    
    Args:
        symbol: Cặp giao dịch (ví dụ: BTCUSDT)
        interval: Khung thời gian (1m, 5m, 15m, 1h, 4h, 1d, etc.)
        limit: Số lượng nến (mặc định 100)
    
    Returns:
        DataFrame với các cột: timestamp, open, high, low, close, volume
    
    Raises:
        SymbolNotFoundError: Khi token không tồn tại trên Binance
    """
    url = "https://api.binance.com/api/v3/klines"
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 400:
                # Lỗi 400 thường là do symbol không tồn tại
                raise SymbolNotFoundError(f"Không tồn tại token '{symbol}' trên Binance")
            else:
                raise
    
    # Chuyển đổi dữ liệu thành DataFrame
    df = pd.DataFrame(data, columns=[
        'timestamp', 'open', 'high', 'low', 'close', 'volume',
        'close_time', 'quote_volume', 'trades', 'taker_buy_base',
        'taker_buy_quote', 'ignore'
    ])
    
    # Chỉ giữ lại các cột cần thiết
    df = df[['timestamp', 'open', 'high', 'low', 'close', 'volume']]
    
    # Chuyển đổi kiểu dữ liệu
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df['open'] = df['open'].astype(float)
    df['high'] = df['high'].astype(float)
    df['low'] = df['low'].astype(float)
    df['close'] = df['close'].astype(float)
    df['volume'] = df['volume'].astype(float)
    
    return df
