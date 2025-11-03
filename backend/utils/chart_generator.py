import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import mplfinance as mpf
import pandas as pd
import tempfile
import os


def create_chart_image(
    klines_df: pd.DataFrame, 
    symbol: str, 
    interval: str,
    entry_price: float = None,
    stop_loss: float = None,
    take_profit: float = None
) -> str:
    """
    Tạo biểu đồ nến và lưu thành file ảnh sử dụng mplfinance
    
    Args:
        klines_df: DataFrame chứa dữ liệu OHLCV
        symbol: Tên cặp giao dịch
        interval: Khung thời gian
        entry_price: Giá vào lệnh để vẽ đường ngang
        stop_loss: Giá dừng lỗ để vẽ đường ngang
        take_profit: Giá chốt lời để vẽ đường ngang
    
    Returns:
        Đường dẫn đến file ảnh đã tạo
    """
    # Chuẩn bị dữ liệu cho mplfinance
    df = klines_df.copy()
    
    # mplfinance yêu cầu DataFrame có index là datetime và các cột chuẩn
    df.set_index('timestamp', inplace=True)
    
    # Đổi tên cột thành chữ hoa (yêu cầu của mplfinance)
    df.columns = [col.capitalize() for col in df.columns]
    
    # Tạo file tạm thời
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
    temp_path = temp_file.name
    temp_file.close()
    
    # Cấu hình style cho biểu đồ
    mc = mpf.make_marketcolors(
        up='#26a69a', down='#ef5350',
        edge='inherit',
        wick={'up':'#26a69a', 'down':'#ef5350'},
        volume={'up':'#26a69a', 'down':'#ef5350'},
        alpha=0.9
    )
    
    s = mpf.make_mpf_style(
        base_mpf_style='nightclouds',
        marketcolors=mc,
        gridstyle='--',
        gridcolor='#333333',  # Fixed: matplotlib không hỗ trợ rgba(), dùng hex
        gridaxis='both',
        y_on_right=False
    )
    
    # Chuẩn bị các đường kẻ ngang cho entry, sl, tp
    hlines = []
    colors = []
    if entry_price and entry_price > 0:
        hlines.append(entry_price)
        colors.append('#1e88e5') # Blue for entry
    if stop_loss and stop_loss > 0:
        hlines.append(stop_loss)
        colors.append('#ef5350') # Red for stop loss
    if take_profit and take_profit > 0:
        hlines.append(take_profit)
        colors.append('#26a69a') # Green for take profit

    plot_kwargs = {
        "type": 'candle',
        "style": s,
        "title": f'{symbol} - {interval}',
        "ylabel": 'Price (USDT)',
        "volume": True,
        "ylabel_lower": 'Volume',
        "savefig": temp_path,
        "figsize": (15, 8),
        "tight_layout": True,
        "warn_too_much_data": 2000 # Tăng giới hạn cảnh báo
    }

    if hlines:
        plot_kwargs['hlines'] = dict(hlines=hlines, colors=colors, linestyle='-.', linewidths=1.5)

    # Vẽ biểu đồ với mplfinance
    mpf.plot(
        df,
        **plot_kwargs
    )
    
    return temp_path
