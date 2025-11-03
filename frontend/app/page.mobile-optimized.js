'use client'

import { useState, useEffect } from 'react'
import axios from 'axios'

export default function Home() {
  const [symbol, setSymbol] = useState('BTCUSDT')
  const [isLoading, setIsLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)
  const [progress, setProgress] = useState(0)
  const [currentStep, setCurrentStep] = useState('')
  const [showAbout, setShowAbout] = useState(false)

  useEffect(() => {
    if (isLoading) {
      setProgress(0)
      setCurrentStep('Đang khởi động phân tích...')
      
      const steps = [
        { time: 1000, progress: 15, text: 'Đang lấy dữ liệu từ Binance...' },
        { time: 3000, progress: 35, text: 'Đang tính toán chỉ báo kỹ thuật...' },
        { time: 5000, progress: 55, text: 'Đang tạo biểu đồ và phân tích...' },
        { time: 8000, progress: 75, text: 'AI Vision đang phân tích biểu đồ...' },
        { time: 11000, progress: 90, text: 'Đang tổng hợp kết quả cuối cùng...' }
      ]

      steps.forEach(({ time, progress, text }) => {
        setTimeout(() => {
          if (isLoading) {
            setProgress(progress)
            setCurrentStep(text)
          }
        }, time)
      })
    }
  }, [isLoading])

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    setError(null)
    setResult(null)
    setIsLoading(true)

    try {
      const apiUrl = `${process.env.NEXT_PUBLIC_API_URL}/analyze`
      const response = await axios.post(apiUrl, {
        symbol: symbol.toUpperCase()
      })
      
      setResult(response.data)
    } catch (err) {
      if (err.response) {
        setError(`Lỗi: ${err.response.data.detail || 'Không thể kết nối đến server'}`)
      } else if (err.request) {
        setError('Không thể kết nối đến Backend API. Vui lòng kiểm tra server đã chạy chưa.')
      } else {
        setError(`Đã xảy ra lỗi: ${err.message}`)
      }
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 relative">
      {/* Animated Background */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute w-96 h-96 bg-purple-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob top-0 -left-4"></div>
        <div className="absolute w-96 h-96 bg-yellow-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-2000 top-0 -right-4"></div>
        <div className="absolute w-96 h-96 bg-pink-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-4000 bottom-0 left-20"></div>
        <div className="absolute inset-0 bg-grid-pattern opacity-10"></div>
      </div>

      {/* Mobile: Single Column | Desktop: 2 Columns */}
      <div className="flex flex-col lg:flex-row lg:h-screen relative z-10">
        
        {/* LEFT: Control Panel - Mobile: Top | Desktop: Left Sidebar */}
        <div className="w-full lg:w-80 lg:flex-shrink-0 bg-slate-900/50 backdrop-blur-xl border-b lg:border-b-0 lg:border-r border-purple-500/20 lg:overflow-y-auto">
          <div className="p-4 sm:p-6 space-y-4 sm:space-y-6">
            
            {/* Header */}
            <div className="text-center">
              <div className="inline-block mb-2 sm:mb-3">
                <div className="flex items-center space-x-2 bg-gradient-to-r from-purple-600 to-blue-600 text-white px-3 sm:px-4 py-1 sm:py-1.5 rounded-full text-xs font-semibold shadow-lg">
                  <span className="relative flex h-2 w-2">
                    <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
                    <span className="relative inline-flex rounded-full h-2 w-2 bg-green-500"></span>
                  </span>
                  <span>AI Live</span>
                </div>
              </div>
              
              <h1 className="text-xl sm:text-2xl font-bold mb-1 sm:mb-2 bg-clip-text text-transparent bg-gradient-to-r from-purple-400 via-pink-400 to-blue-400">
                ⚡ Crypto Analyzer
              </h1>
              <p className="text-xs text-gray-400">
                AI-Powered Technical Analysis
              </p>
            </div>

            {/* Input Form */}
            <form onSubmit={handleSubmit} className="space-y-3 sm:space-y-4">
              <div>
                <label className="block text-xs font-semibold text-purple-300 mb-2">
                  Chọn Cặp Tiền:
                </label>
                <input
                  type="text"
                  value={symbol}
                  onChange={(e) => setSymbol(e.target.value)}
                  placeholder="e.g., BTCUSDT"
                  className="w-full bg-slate-800/50 border border-purple-500/30 rounded-lg px-3 sm:px-4 py-2 sm:py-2.5 text-white placeholder-gray-500 focus:outline-none focus:border-purple-500 focus:ring-2 focus:ring-purple-500/20 transition text-sm sm:text-base"
                />
              </div>

              {/* Quick Select Buttons */}
              <div>
                <p className="text-xs font-semibold text-purple-300 mb-2">Lựa Chọn Nhanh:</p>
                <div className="grid grid-cols-2 sm:grid-cols-2 gap-2">
                  {['BTC', 'ETH', 'BNB', 'SOL'].map((coin) => (
                    <button
                      key={coin}
                      type="button"
                      onClick={() => setSymbol(`${coin}USDT`)}
                      className={`py-2 sm:py-2.5 px-2 sm:px-3 rounded-lg font-semibold text-xs sm:text-sm transition ${
                        symbol === `${coin}USDT`
                          ? 'bg-purple-600 text-white shadow-lg'
                          : 'bg-slate-800/50 text-gray-300 border border-purple-500/30 hover:border-purple-500'
                      }`}
                    >
                      {coin}
                    </button>
                  ))}
                </div>
              </div>

              {/* Submit Button */}
              <button
                type="submit"
                disabled={isLoading}
                className={`w-full py-2.5 sm:py-3 px-4 rounded-lg font-bold text-white text-sm sm:text-base transition ${
                  isLoading
                    ? 'bg-gray-600 cursor-not-allowed'
                    : 'bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700 shadow-lg'
                }`}
              >
                {isLoading ? '⏳ Đang Phân Tích...' : '🚀 Phân Tích Ngay!'}
              </button>
            </form>

            {/* Progress Bar (Mobile: Hidden on desktop after results) */}
            {isLoading && (
              <div className="space-y-2 sm:space-y-3">
                <div className="bg-slate-800/50 rounded-lg p-3 sm:p-4 border border-purple-500/30">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-semibold text-purple-300">Tiến Độ</span>
                    <span className="text-xs font-bold text-purple-400">{progress}%</span>
                  </div>
                  <div className="w-full bg-slate-700 rounded-full h-2 overflow-hidden">
                    <div
                      className="bg-gradient-to-r from-purple-500 to-blue-500 h-full transition-all duration-300 rounded-full"
                      style={{ width: `${progress}%` }}
                    ></div>
                  </div>
                  <p className="text-xs text-gray-400 mt-2">{currentStep}</p>
                </div>
              </div>
            )}

            {/* Error Message */}
            {error && (
              <div className="bg-red-500/20 border border-red-500/50 rounded-lg p-3 sm:p-4">
                <p className="text-red-200 text-xs sm:text-sm">{error}</p>
              </div>
            )}

            {/* About Button (Mobile Toggle) */}
            <button
              onClick={() => setShowAbout(!showAbout)}
              className="w-full py-2 px-3 text-xs text-gray-400 hover:text-gray-300 border border-gray-600/30 rounded-lg transition lg:hidden"
            >
              {showAbout ? '▼ Ẩn' : '▶ Xem'} Thông Tin
            </button>

            {/* About Section (Mobile: Expandable | Desktop: Always Visible) */}
            <div className={`space-y-3 ${showAbout ? 'block' : 'hidden'} lg:block`}>
              <div className="bg-gradient-to-br from-indigo-900/30 to-purple-900/30 rounded-lg p-3 sm:p-4 border border-indigo-500/20">
                <h3 className="font-bold text-indigo-300 text-xs sm:text-sm mb-2">📊 Về Bot:</h3>
                <ul className="text-gray-300 text-xs space-y-1">
                  <li>• Logic Bot: EMA, MACD, RSI, ADX, Bollinger Bands, Stochastic RSI</li>
                  <li>• Vision Bot: AI phân tích biểu đồ</li>
                  <li>• Entry/SL/TP: Tự động tính toán</li>
                  <li>• Multi-Timeframe: D1, H4, H1, M30, M15</li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        {/* RIGHT: Results - Mobile: Below | Desktop: Right Side */}
        <div className="flex-1 lg:overflow-y-auto">
          {!isLoading && !result && !error && (
            <div className="flex items-center justify-center min-h-[50vh] lg:min-h-screen px-4">
              <div className="text-center">
                <div className="text-4xl sm:text-6xl mb-4">📈</div>
                <h2 className="text-xl sm:text-2xl font-bold text-white mb-2">Sẵn Sàng Phân Tích</h2>
                <p className="text-gray-400 text-sm sm:text-base">Nhập ký hiệu tiền và bấm "Phân Tích Ngay!"</p>
              </div>
            </div>
          )}

          {result && !isLoading && (
            <div className="p-4 sm:p-8 space-y-4 sm:space-y-6">
              
              {/* Final Signal Card */}
              <div className={`rounded-xl sm:rounded-2xl p-4 sm:p-8 border-2 shadow-2xl ${
                result.final_signal === 'MUA'
                  ? 'bg-green-500/20 border-green-500/50'
                  : result.final_signal === 'BÁN'
                  ? 'bg-red-500/20 border-red-500/50'
                  : 'bg-yellow-500/20 border-yellow-500/50'
              }`}>
                <div className="text-center">
                  <p className="text-gray-400 text-xs sm:text-sm mb-2">📊 Tín Hiệu Cuối Cùng</p>
                  <h2 className={`text-3xl sm:text-5xl font-bold mb-2 ${
                    result.final_signal === 'MUA'
                      ? 'text-green-400'
                      : result.final_signal === 'BÁN'
                      ? 'text-red-400'
                      : 'text-yellow-400'
                  }`}>
                    {result.final_signal}
                  </h2>
                  <p className="text-gray-300 text-sm sm:text-base">{result.symbol}</p>
                </div>
              </div>

              {/* Order Recommendation Card */}
              {result.final_signal !== 'CHỜ ĐỢI' && (
                <div className="bg-gradient-to-br from-indigo-900/50 to-slate-800/50 rounded-xl sm:rounded-2xl p-4 sm:p-8 border border-indigo-500/30">
                  <div className="flex items-center mb-4 sm:mb-6">
                    <span className="text-2xl sm:text-3xl mr-3">🎯</span>
                    <h3 className="text-lg sm:text-2xl font-bold text-white">Trading Recommendation</h3>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 sm:gap-4 mb-4">
                    <div className="bg-slate-800/50 rounded-lg sm:rounded-xl p-3 sm:p-4 border-2 border-indigo-500/50">
                      <p className="text-indigo-400 text-xs sm:text-sm font-semibold mb-1">💰 Entry</p>
                      <p className="text-white text-lg sm:text-2xl font-bold">${result.entry_price?.toFixed(2)}</p>
                    </div>
                    <div className="bg-slate-800/50 rounded-lg sm:rounded-xl p-3 sm:p-4 border-2 border-red-500/50">
                      <p className="text-red-400 text-xs sm:text-sm font-semibold mb-1">🛑 SL</p>
                      <p className="text-white text-lg sm:text-2xl font-bold">${result.stop_loss?.toFixed(2)}</p>
                    </div>
                    <div className="bg-slate-800/50 rounded-lg sm:rounded-xl p-3 sm:p-4 border-2 border-green-500/50">
                      <p className="text-green-400 text-xs sm:text-sm font-semibold mb-1">🎁 TP</p>
                      <p className="text-white text-lg sm:text-2xl font-bold">${result.take_profit?.toFixed(2)}</p>
                    </div>
                  </div>

                  {result.entry_price && result.stop_loss && result.take_profit && (
                    <div className="bg-slate-800/50 rounded-lg sm:rounded-xl p-3 sm:p-4 border border-indigo-500/20">
                      <p className="text-gray-400 text-xs sm:text-sm">R:R Ratio</p>
                      <p className="text-indigo-400 font-bold text-lg sm:text-2xl">
                        1 : {((result.take_profit - result.entry_price) / (result.entry_price - result.stop_loss)).toFixed(2)}
                      </p>
                    </div>
                  )}
                </div>
              )}

              {/* Logic Bot Analysis - Collapsible on Mobile */}
              <LogicBotSection result={result} />

              {/* Vision Analysis - Collapsible on Mobile */}
              <VisionBotSection result={result} />

              {/* Disclaimer */}
              <div className="bg-yellow-500/10 border border-yellow-500/20 rounded-lg sm:rounded-xl p-3 sm:p-4">
                <p className="text-yellow-200 text-xs sm:text-sm">
                  ⚠️ Đây là phân tích kỹ thuật chỉ mang tính tham khảo, không phải lời khuyên đầu tư.
                </p>
              </div>

              {/* Refresh Button */}
              <button
                onClick={() => setResult(null)}
                className="w-full py-2.5 sm:py-3 bg-purple-600/50 hover:bg-purple-600 border border-purple-500/50 rounded-lg text-white font-semibold transition text-sm sm:text-base"
              >
                ↻ Phân Tích Lại
              </button>
            </div>
          )}
        </div>
      </div>
    </main>
  )
}

// Collapsible Logic Bot Section (Mobile Optimized)
function LogicBotSection({ result }) {
  const [expanded, setExpanded] = useState(false)

  return (
    <div className="bg-gradient-to-br from-blue-900/50 to-slate-800/50 rounded-xl sm:rounded-2xl p-4 sm:p-8 border border-blue-500/30">
      <button
        onClick={() => setExpanded(!expanded)}
        className="w-full flex items-center justify-between mb-4"
      >
        <div className="flex items-center">
          <span className="text-2xl mr-3">🧮</span>
          <h3 className="text-lg sm:text-2xl font-bold text-white">Logic Bot</h3>
        </div>
        <span className={`text-xl transition ${expanded ? 'rotate-180' : ''}`}>▼</span>
      </button>

      {expanded && (
        <div className="space-y-3">
          {['D1', 'H4', 'H1', 'M30', 'M15'].map((timeframe) => {
            const key = timeframe === 'D1' ? 'trend_D1' : timeframe === 'H4' ? 'trend_H4' : timeframe === 'H1' ? 'trend_H1' : timeframe === 'M30' ? 'signal_M30' : 'signal_M15'
            const detailKey = key + '_detail'
            
            return (
              <div key={timeframe} className="bg-slate-800/50 rounded-lg p-3 border-l-4 border-blue-500">
                <p className="text-blue-400 text-xs sm:text-sm font-semibold">{timeframe}</p>
                <p className="text-white text-sm sm:text-base font-bold">{result.logic_analysis?.[key]}</p>
                <p className="text-gray-400 text-xs mt-1">{result.logic_analysis?.[detailKey]}</p>
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}

// Collapsible Vision Bot Section (Mobile Optimized)
function VisionBotSection({ result }) {
  const [expanded, setExpanded] = useState(false)

  return (
    <div className="bg-gradient-to-br from-purple-900/50 to-slate-800/50 rounded-xl sm:rounded-2xl p-4 sm:p-8 border border-purple-500/30">
      <button
        onClick={() => setExpanded(!expanded)}
        className="w-full flex items-center justify-between mb-4"
      >
        <div className="flex items-center">
          <span className="text-2xl mr-3">👁️</span>
          <h3 className="text-lg sm:text-2xl font-bold text-white">Vision Bot</h3>
        </div>
        <span className={`text-xl transition ${expanded ? 'rotate-180' : ''}`}>▼</span>
      </button>

      {expanded && (
        <p className="text-gray-300 text-sm leading-relaxed">
          {result.vision_analysis}
        </p>
      )}
    </div>
  )
}
