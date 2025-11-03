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
  const [expandedLogic, setExpandedLogic] = useState(false)
  const [expandedVision, setExpandedVision] = useState(false)

  // Danh sách crypto phổ biến
  const cryptoList = [
    { symbol: 'BTCUSDT', name: '₿ Bitcoin' },
    { symbol: 'ETHUSDT', name: 'Ξ Ethereum' },
    { symbol: 'BNBUSDT', name: '🔶 BNB' },
    { symbol: 'SOLUSDT', name: '◎ Solana' },
    { symbol: 'XRPUSDT', name: '✕ XRP' },
    { symbol: 'ADAUSDT', name: '₳ Cardano' },
    { symbol: 'DOGEUSDT', name: 'Ð Dogecoin' },
    { symbol: 'MATICUSDT', name: '⬡ Polygon' },
    { symbol: 'DOTUSDT', name: '● Polkadot' },
    { symbol: 'AVAXUSDT', name: '🔺 Avalanche' },
    { symbol: 'SHIBUSDT', name: '🐕 Shiba Inu' },
    { symbol: 'LTCUSDT', name: 'Ł Litecoin' },
    { symbol: 'LINKUSDT', name: '🔗 Chainlink' },
    { symbol: 'UNIUSDT', name: '🦄 Uniswap' },
    { symbol: 'ATOMUSDT', name: '⚛ Cosmos' },
    { symbol: 'ETCUSDT', name: 'Ethereum Classic' },
    { symbol: 'XLMUSDT', name: '✦ Stellar' },
    { symbol: 'XMRUSDT', name: 'ɱ Monero' },
    { symbol: 'BCHUSDT', name: 'Bitcoin Cash' },
    { symbol: 'FILUSDT', name: '⨎ Filecoin' },
    { symbol: 'APTUSDT', name: 'Aptos' },
    { symbol: 'ARBUSDT', name: 'Arbitrum' },
    { symbol: 'OPUSDT', name: 'Optimism' },
    { symbol: 'INJUSDT', name: 'Injective' },
    { symbol: 'NEARUSDT', name: 'NEAR Protocol' },
    { symbol: 'PEPEUSDT', name: '🐸 Pepe' },
    { symbol: 'RNDRUSDT', name: 'Render' },
    { symbol: 'SUIUSDT', name: 'Sui' },
    { symbol: 'ALGOUSDT', name: 'Algorand' },
    { symbol: 'TRXUSDT', name: '₮ TRON' },
  ]

  // Helper function để format giá với độ chính xác cao cho coin nhỏ
  const formatPrice = (price) => {
    if (!price) return '—';
    
    // Nếu giá < 0.01, hiển thị tối thiểu 10 chữ số thập phân
    if (price < 0.01) {
      return price.toFixed(10).replace(/\.?0+$/, ''); // Remove trailing zeros
    }
    // Nếu giá < 1, hiển thị 8 chữ số
    else if (price < 1) {
      return price.toFixed(8).replace(/\.?0+$/, '');
    }
    // Nếu giá < 100, hiển thị 4 chữ số
    else if (price < 100) {
      return price.toFixed(4).replace(/\.?0+$/, '');
    }
    // Nếu giá >= 100, hiển thị 2 chữ số
    else {
      return price.toFixed(2);
    }
  };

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
    
    // Reset state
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
        // Xử lý lỗi từ backend
        const detail = err.response.data.detail || 'Không thể kết nối đến server'
        
        // Kiểm tra nếu là lỗi token không tồn tại
        if (err.response.status === 404 || detail.includes('Không tồn tại token')) {
          setError(`❌ Không tồn tại token '${symbol.toUpperCase()}' trên Binance. Vui lòng kiểm tra lại tên token.`)
        } else {
          setError(`❌ Lỗi: ${detail}`)
        }
      } else if (err.request) {
        setError('❌ Không thể kết nối đến Backend API. Vui lòng kiểm tra server đã chạy chưa.')
      } else {
        setError(`❌ Đã xảy ra lỗi: ${err.message}`)
      }
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 relative overflow-hidden">
      {/* Static Background Blobs - Removed animation for performance */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute w-96 h-96 bg-purple-500 rounded-full mix-blend-multiply filter blur-3xl opacity-15 top-0 -left-4"></div>
        <div className="absolute w-96 h-96 bg-yellow-500 rounded-full mix-blend-multiply filter blur-3xl opacity-15 top-0 -right-4"></div>
        <div className="absolute w-96 h-96 bg-pink-500 rounded-full mix-blend-multiply filter blur-3xl opacity-15 bottom-0 left-20"></div>
        <div className="absolute inset-0 bg-grid-pattern opacity-10"></div>
      </div>

      {/* Main Layout: Mobile-First Responsive */}
      <div className="flex flex-col lg:flex-row h-screen relative z-10">
        {/* LEFT SIDEBAR - Control Panel (Mobile: Top, Desktop: Left) */}
        <div className="w-full lg:w-80 lg:flex-shrink-0 glass-strong lg:border-r border-b lg:border-b-0 border-purple-500/30 overflow-y-auto animate-slide-in-left">
          <div className="p-4 sm:p-6 space-y-4 sm:space-y-6">
            {/* Header */}
            <div className="text-center">
              <div className="inline-block mb-3">
                <div className="flex items-center space-x-2 bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600 text-white px-4 py-1.5 rounded-full text-xs font-semibold shadow-glow">
                  <span className="relative flex h-2 w-2">
                    <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-green-400 opacity-75"></span>
                    <span className="relative inline-flex rounded-full h-2 w-2 bg-green-500"></span>
                  </span>
                  <span>Synaptic AI</span>
                </div>
              </div>
              
              <h1 className="text-xl sm:text-2xl font-bold mb-2 bg-clip-text text-transparent bg-gradient-to-r from-purple-400 via-pink-400 to-blue-400 text-glow animate-scale-in">
                ⚡ Synaptic AI
              </h1>
              <p className="text-xs text-gray-400">
                AI-Powered Technical Analysis
              </p>
            </div>

            <div className="border-t border-purple-500/30"></div>

            {/* Form */}
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="relative">
                <label htmlFor="symbol" className="block text-sm font-semibold text-gray-200 mb-2 flex items-center">
                  <span className="mr-2 text-lg">🎯</span>
                  <span className="text-glow-blue">Symbol</span>
                </label>
                
                {/* Input Text */}
                <div className="relative group mb-2">
                  <input
                    type="text"
                    id="symbol"
                    value={symbol}
                    onChange={(e) => setSymbol(e.target.value.toUpperCase())}
                    className="w-full px-4 py-3 glass-strong rounded-lg focus:ring-2 focus:ring-purple-500/50 focus:border-purple-500 text-white font-bold text-sm placeholder-gray-500 transition-all duration-300 hover-glow"
                    placeholder="BTCUSDT"
                    disabled={isLoading}
                  />
                  <div className="absolute inset-0 rounded-lg bg-gradient-to-r from-purple-500/0 via-purple-500/5 to-blue-500/0 opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none"></div>
                </div>
                
                {/* Dropdown */}
                <div className="relative group">
                  <select
                    value={symbol}
                    onChange={(e) => setSymbol(e.target.value)}
                    className="w-full px-3 py-2 glass-strong rounded-lg text-gray-300 text-xs transition-all duration-300 hover:ring-2 hover:ring-purple-500/30 cursor-pointer appearance-none"
                    disabled={isLoading}
                    style={{
                      backgroundImage: `url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' fill='none' viewBox='0 0 20 20'%3e%3cpath stroke='%239333ea' stroke-linecap='round' stroke-linejoin='round' stroke-width='1.5' d='M6 8l4 4 4-4'/%3e%3c/svg%3e")`,
                      backgroundPosition: 'right 0.5rem center',
                      backgroundRepeat: 'no-repeat',
                      backgroundSize: '1.2em 1.2em',
                      paddingRight: '2rem'
                    }}
                  >
                    {cryptoList.map((crypto) => (
                      <option 
                        key={crypto.symbol} 
                        value={crypto.symbol}
                        className="bg-slate-800 text-white"
                      >
                        {crypto.name}
                      </option>
                    ))}
                  </select>
                </div>
                
                <p className="text-xs text-gray-500 mt-1.5">
                  💎 Nhập hoặc chọn từ dropdown
                </p>
              </div>
              
              <button
                type="submit"
                disabled={isLoading}
                className="w-full bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600 hover:from-purple-700 hover:via-pink-700 hover:to-blue-700 text-white font-bold py-3 px-6 rounded-lg transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed shadow-glow-lg hover:shadow-glow-lg transform hover:scale-[1.02] disabled:hover:scale-100 flex items-center justify-center space-x-2 text-sm btn-ripple relative overflow-hidden"
              >
                {isLoading ? (
                  <>
                    <svg className="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                    </svg>
                    <span>Analyzing...</span>
                  </>
                ) : (
                  <>
                    <span className="text-lg">🚀</span>
                    <span>Analyze Now</span>
                  </>
                )}
              </button>
            </form>

            {/* Status Info - Collapsible on mobile */}
            <div className="hidden lg:block glass-strong rounded-lg p-4 border border-purple-500/20 card-hover">
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 animate-pulse-glow">
                  <div className="w-10 h-10 bg-gradient-to-br from-purple-500 to-blue-500 rounded-lg flex items-center justify-center shadow-glow">
                    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                    </svg>
                  </div>
                </div>
                <div>
                  <h4 className="text-sm font-bold text-white mb-1 text-glow-blue">Bot hoạt động như thế nào</h4>
                  <ul className="text-xs text-gray-400 space-y-1">
                    <li className="flex items-start"><span className="mr-1">•</span> <span>Logic Bot: EMA, MACD, RSI, ADX</span></li>
                    <li className="flex items-start"><span className="mr-1">•</span> <span>Vision Bot: AI chuyên phân tích biểu đồ nến</span></li>
                    <li className="flex items-start"><span className="mr-1">•</span> <span>AI Tổng hợp: Đưa ra quyết định thông minh</span></li>
                    <li className="flex items-start"><span className="mr-1">•</span> <span>Lưu ý: Chỉ hỗ trợ các cặp giao dịch có trên Binance</span></li>
                  </ul>
                </div>
              </div>
            </div>

            {/* Footer */}
            <div className="text-center pt-4 border-t border-purple-500/30">
              <p className="text-xs text-gray-500 mb-2">Bản quyền thuộc về</p>
              <div className="flex items-center justify-center space-x-2 text-xs text-gray-400">
                <span className="px-2 py-1 glass rounded-full">H2O Team</span>
                <span>-</span>
                <span className="px-2 py-1 glass rounded-full">Since 2025</span>
              </div>
            </div>
          </div>
        </div>

        {/* RIGHT SIDE - Main Display Area (Mobile: Below, Desktop: Right) */}
        <div className="w-full lg:flex-1 overflow-y-auto">
          <div className="p-4 sm:p-6 md:p-8 space-y-4 sm:space-y-6">
            
            {/* Loading State */}
            {isLoading && (
              <div className="bg-gradient-to-br from-slate-800/90 to-purple-900/90 backdrop-blur-xl rounded-2xl shadow-2xl p-6 sm:p-8 md:p-12 border border-purple-500/30 animate-fade-in">
                <div className="text-center">
                  <div className="relative inline-block mb-6">
                    <div className="absolute inset-0 bg-gradient-to-r from-purple-600 to-blue-600 rounded-full blur-xl opacity-50 animate-pulse"></div>
                    <div className="relative flex items-center justify-center w-20 sm:w-24 h-20 sm:h-24 bg-gradient-to-br from-purple-600 to-blue-600 rounded-full shadow-lg">
                      <svg className="animate-spin h-10 sm:h-12 w-10 sm:w-12 text-white" fill="none" viewBox="0 0 24 24">
                        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                      </svg>
                    </div>
                  </div>
                  
                  <h3 className="text-xl sm:text-2xl md:text-3xl font-bold text-white mb-3">
                    🤖 AI đang phân tích {symbol}
                  </h3>
                  <p className="text-sm sm:text-base text-gray-300 mb-6">
                    Vui lòng đợi 10-15 giây...
                  </p>
                  
                  {/* Progress Bar */}
                  <div className="max-w-md mx-auto mb-6">
                    <div className="flex justify-between text-xs sm:text-sm text-gray-400 mb-2">
                      <span>{currentStep}</span>
                      <span>{progress}%</span>
                    </div>
                    <div className="w-full bg-slate-700 rounded-full h-3 overflow-hidden">
                      <div 
                        className="h-full bg-gradient-to-r from-purple-600 via-pink-500 to-blue-600 rounded-full transition-all duration-500 ease-out shadow-lg shadow-purple-500/50"
                        style={{ width: `${progress}%` }}
                      ></div>
                    </div>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 mt-6 sm:mt-8 text-left">
                    <div className="bg-slate-800/50 rounded-lg p-3 sm:p-4 border border-slate-700">
                      <div className="flex items-start space-x-3">
                        <div className="flex-shrink-0 mt-1">
                          {progress > 15 ? (
                            <span className="text-green-400">✓</span>
                          ) : (
                            <div className="animate-spin rounded-full h-4 w-4 border-2 border-purple-500 border-t-transparent"></div>
                          )}
                        </div>
                        <div>
                          <p className="text-white font-semibold text-sm">📊 Binance Data</p>
                          <p className="text-xs text-gray-400">Lấy dữ liệu D1, H4, M15</p>
                        </div>
                      </div>
                    </div>

                    <div className="bg-slate-800/50 rounded-lg p-3 sm:p-4 border border-slate-700">
                      <div className="flex items-start space-x-3">
                        <div className="flex-shrink-0 mt-1">
                          {progress > 35 ? (
                            <span className="text-green-400">✓</span>
                          ) : (
                            <div className="animate-spin rounded-full h-4 w-4 border-2 border-purple-500 border-t-transparent"></div>
                          )}
                        </div>
                        <div>
                          <p className="text-white font-semibold text-sm">🧮 Logic Bot</p>
                          <p className="text-xs text-gray-400">Phân tích chỉ báo kỹ thuật</p>
                        </div>
                      </div>
                    </div>

                    <div className="bg-slate-800/50 rounded-lg p-3 sm:p-4 border border-slate-700">
                      <div className="flex items-start space-x-3">
                        <div className="flex-shrink-0 mt-1">
                          {progress > 75 ? (
                            <span className="text-green-400">✓</span>
                          ) : (
                            <div className="animate-spin rounded-full h-4 w-4 border-2 border-purple-500 border-t-transparent"></div>
                          )}
                        </div>
                        <div>
                          <p className="text-white font-semibold text-sm">👁️ Vision Bot</p>
                          <p className="text-xs text-gray-400">Phân tích biểu đồ bằng AI</p>
                        </div>
                      </div>
                    </div>

                    <div className="bg-slate-800/50 rounded-lg p-3 sm:p-4 border border-slate-700">
                      <div className="flex items-start space-x-3">
                        <div className="flex-shrink-0 mt-1">
                          {progress > 90 ? (
                            <span className="text-green-400">✓</span>
                          ) : (
                            <div className="animate-spin rounded-full h-4 w-4 border-2 border-purple-500 border-t-transparent"></div>
                          )}
                        </div>
                        <div>
                          <p className="text-white font-semibold text-sm">🎯 Synthesizer</p>
                          <p className="text-xs text-gray-400">Tổng hợp kết quả</p>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Empty State */}
            {!isLoading && !result && !error && (
              <div className="h-auto lg:h-full flex items-center justify-center py-8 lg:py-0">
                <div className="text-center max-w-2xl px-4">
                  <div className="mb-4 sm:mb-6 animate-float">
                    <div className="inline-block p-6 sm:p-8 bg-gradient-to-br from-purple-600/20 to-blue-600/20 rounded-3xl border-2 border-purple-500/30">
                      <svg className="w-16 sm:w-20 md:w-24 h-16 sm:h-20 md:h-24 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                      </svg>
                    </div>
                  </div>
                  
                  <h2 className="text-2xl sm:text-3xl font-bold text-white mb-3 sm:mb-4">
                    Chào mừng đến với Crypto Analyzer AI
                  </h2>
                  <p className="text-xs sm:text-base text-gray-400 mb-6 sm:mb-8 leading-relaxed">
                    Nhập mã crypto bên trái (hoặc phía trên trên mobile) và nhấn <span className="text-purple-400 font-semibold">"Analyze Now"</span> để bắt đầu phân tích.
                    AI sẽ tổng hợp dữ liệu từ Logic Bot và Vision Bot để đưa ra nhận định chính xác.
                  </p>
                  
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 sm:gap-4 text-left">
                    <div className="bg-slate-800/50 rounded-xl p-4 border border-slate-700">
                      <div className="text-2xl mb-2">📊</div>
                      <h3 className="text-white font-semibold mb-1 text-sm">Multi-Timeframe</h3>
                      <p className="text-xs text-gray-400">D1, H4, H1, M30, M15</p>
                    </div>
                    
                    <div className="bg-slate-800/50 rounded-xl p-4 border border-slate-700">
                      <div className="text-2xl mb-2">🤖</div>
                      <h3 className="text-white font-semibold mb-1 text-sm">AI-Powered</h3>
                      <p className="text-xs text-gray-400">Synaptic AI</p>
                    </div>
                    
                    <div className="bg-slate-800/50 rounded-xl p-4 border border-slate-700">
                      <div className="text-2xl mb-2">⚡</div>
                      <h3 className="text-white font-semibold mb-1 text-sm">Real-time Data</h3>
                      <p className="text-xs text-gray-400">Binance API</p>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Error Message */}
            {error && !isLoading && (
              <div className="bg-red-500/10 backdrop-blur-xl border-2 border-red-500/50 p-6 rounded-2xl shadow-2xl animate-shake">
                <div className="flex items-start">
                  <div className="flex-shrink-0">
                    <div className="w-12 h-12 bg-red-500 rounded-full flex items-center justify-center">
                      <svg className="h-6 w-6 text-white" viewBox="0 0 20 20" fill="currentColor">
                        <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                      </svg>
                    </div>
                  </div>
                  <div className="ml-4">
                    <h3 className="text-lg font-bold text-red-400 mb-1">❌ Lỗi xảy ra</h3>
                    <p className="text-sm text-gray-300">{error}</p>
                  </div>
                </div>
              </div>
            )}

            {/* Results */}
            {result && !isLoading && (
              <div className="space-y-6 animate-fade-in">
                {/* Final Signal Card */}
                <div className="bg-gradient-to-br from-slate-800/90 to-purple-900/90 backdrop-blur-xl rounded-2xl shadow-2xl p-8 border border-purple-500/30 relative overflow-hidden">
                  <div className="absolute top-0 right-0 w-64 h-64 bg-purple-500 rounded-full filter blur-3xl opacity-10 animate-pulse"></div>
                  <div className="absolute bottom-0 left-0 w-64 h-64 bg-blue-500 rounded-full filter blur-3xl opacity-10 animate-pulse animation-delay-2000"></div>
                  
                  <div className="relative z-10">
                    <div className="flex items-center justify-between mb-6">
                      <h2 className="text-2xl font-bold text-white flex items-center">
                        <span className="mr-3">📊</span>
                        {result.symbol}
                      </h2>
                      <div className="text-sm text-gray-400">
                        {new Date().toLocaleTimeString('vi-VN')}
                      </div>
                    </div>
                    
                    <div className="flex items-center justify-center mb-6">
                      <div className={`text-5xl font-bold px-12 py-6 rounded-2xl border-4 shadow-2xl transform hover:scale-105 transition-transform duration-300 ${
                        result.final_signal.includes('LONG')
                          ? 'bg-gradient-to-br from-green-500 to-emerald-600 border-green-400 text-white shadow-green-500/50' 
                          : result.final_signal.includes('SHORT')
                          ? 'bg-gradient-to-br from-red-500 to-rose-600 border-red-400 text-white shadow-red-500/50'
                          : 'bg-gradient-to-br from-yellow-500 to-orange-600 border-yellow-400 text-white shadow-yellow-500/50'
                      }`}>
                        {result.final_signal.includes('LONG') ? '📈 ' : result.final_signal.includes('SHORT') ? '📉 ' : '⏸️ '}
                        {result.final_signal}
                      </div>
                    </div>

                    <div className="bg-slate-800/50 rounded-xl p-6 mb-6 border border-slate-700">
                      <h3 className="font-bold text-purple-400 mb-3 flex items-center text-lg">
                        <span className="mr-2">💡</span>
                        Kết luận AI:
                      </h3>
                      <p className="text-gray-200 leading-relaxed text-base">{result.conclusion}</p>
                    </div>

                    <div className="flex items-center justify-center">
                      <div className={`px-6 py-3 rounded-full border-2 ${
                        result.consensus 
                          ? 'bg-green-500/20 border-green-500 text-green-400' 
                          : 'bg-yellow-500/20 border-yellow-500 text-yellow-400'
                      }`}>
                        {result.consensus ? (
                          <span className="font-semibold flex items-center">
                            <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                            </svg>
                            Đồng thuận cao giữa phân tích Logic và AI Vision
                          </span>
                        ) : (
                          <span className="font-semibold flex items-center">
                            <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                              <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                            </svg>
                            Bất đồng thuận phân tích giữa Logic và AI Vision
                          </span>
                        )}
                      </div>
                    </div>
                  </div>
                </div>

                {/* Order Recommendation Card */}
                {result.final_signal !== 'CHỜ ĐỢI' && (
                  <div className="bg-gradient-to-br from-indigo-900/50 to-slate-800/50 backdrop-blur-xl rounded-2xl shadow-2xl p-6 sm:p-8 border border-indigo-500/30">
                    <div className="flex items-center mb-4 sm:mb-6">
                      <div className="w-10 sm:w-12 h-10 sm:h-12 bg-gradient-to-br from-indigo-500 to-blue-500 rounded-xl flex items-center justify-center mr-3 sm:mr-4 shadow-lg">
                        <span className="text-xl sm:text-2xl">🎯</span>
                      </div>
                      <div>
                        <h3 className="text-lg sm:text-2xl font-bold text-white">Trading Recommendation</h3>
                        <p className="text-xs sm:text-sm text-gray-400">Khuyến cáo giao dịch</p>
                      </div>
                    </div>

                    {/* Grid for order prices */}
                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 sm:gap-4 mb-6">
                      <div className="bg-slate-800/50 rounded-xl p-4 sm:p-6 border-2 border-indigo-500/50 hover:border-indigo-400 transition">
                        <div className="flex items-center justify-between mb-2">
                          <span className="text-xs sm:text-sm font-semibold text-indigo-400">💰 Entry Price</span>
                          <span className="text-xs bg-indigo-500/20 text-indigo-300 px-2 sm:px-3 py-1 rounded-full">Buy Here</span>
                        </div>
                        <div className="text-2xl sm:text-3xl font-bold text-white">
                          ${formatPrice(result.entry_price)}
                        </div>
                        <p className="text-xs text-gray-400 mt-2">Giá vào lệnh ({result.symbol})</p>
                      </div>

                      {/* Stop Loss */}
                      <div className="bg-slate-800/50 rounded-xl p-4 sm:p-6 border-2 border-red-500/50 hover:border-red-400 transition">
                        <div className="flex items-center justify-between mb-2">
                          <span className="text-xs sm:text-sm font-semibold text-red-400">🛑 Stop Loss</span>
                          <span className="text-xs bg-red-500/20 text-red-300 px-2 sm:px-3 py-1 rounded-full">Lỗ</span>
                        </div>
                        <div className="text-2xl sm:text-3xl font-bold text-white">
                          ${formatPrice(result.stop_loss)}
                        </div>
                        <p className="text-xs text-gray-400 mt-2">
                          {result.entry_price && result.stop_loss 
                            ? `${(((result.entry_price - result.stop_loss) / result.entry_price) * 100).toFixed(2)}% risk`
                            : 'Risk'}
                        </p>
                      </div>

                      {/* Take Profit */}
                      <div className="bg-slate-800/50 rounded-xl p-4 sm:p-6 border-2 border-green-500/50 hover:border-green-400 transition">
                        <div className="flex items-center justify-between mb-2">
                          <span className="text-xs sm:text-sm font-semibold text-green-400">🎁 Take Profit</span>
                          <span className="text-xs bg-green-500/20 text-green-300 px-2 sm:px-3 py-1 rounded-full">Lãi</span>
                        </div>
                        <div className="text-2xl sm:text-3xl font-bold text-white">
                          ${formatPrice(result.take_profit)}
                        </div>
                        <p className="text-xs text-gray-400 mt-2">
                          {result.entry_price && result.take_profit 
                            ? `${(((result.take_profit - result.entry_price) / result.entry_price) * 100).toFixed(2)}% profit`
                            : 'Profit'}
                        </p>
                      </div>
                    </div>

                    {/* Risk/Reward Ratio */}
                    {result.entry_price && result.stop_loss && result.take_profit && (
                      <div className="bg-gradient-to-r from-slate-800/50 to-indigo-900/30 rounded-xl p-4 border border-indigo-500/20">
                        <div className="flex items-center justify-between">
                          <span className="text-sm font-semibold text-gray-300">📊 Risk/Reward Ratio:</span>
                          <div className="text-xl font-bold text-indigo-400">
                            1 : {(
                              Math.abs((result.take_profit - result.entry_price) / (result.entry_price - result.stop_loss))
                            ).toFixed(2)}
                          </div>
                        </div>
                        <p className="text-xs text-gray-400 mt-2">
                          {result.final_signal.includes('LONG') ? '📈' : '📉'} 
                          {result.final_signal.includes('LONG')
                            ? ` ${result.final_signal} ${result.symbol} tại ${formatPrice(result.entry_price)}, SL: ${formatPrice(result.stop_loss)} (-3%), TP: ${formatPrice(result.take_profit)} (+5%)`
                            : ` ${result.final_signal} ${result.symbol} tại ${formatPrice(result.entry_price)}, SL: ${formatPrice(result.stop_loss)} (+3%), TP: ${formatPrice(result.take_profit)} (-5%)`
                          }
                        </p>
                      </div>
                    )}
                  </div>
                )}

                {/* Logic Analysis */}
                <div className="bg-gradient-to-br from-blue-900/50 to-slate-800/50 backdrop-blur-xl rounded-2xl shadow-2xl p-6 sm:p-8 border border-blue-500/30">
                  <div className="flex items-center mb-4 sm:mb-6">
                    <div className="w-10 sm:w-12 h-10 sm:h-12 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-xl flex items-center justify-center mr-3 sm:mr-4 shadow-lg">
                      <span className="text-xl sm:text-2xl">🧮</span>
                    </div>
                    <div>
                      <h3 className="text-lg sm:text-2xl font-bold text-white">Logic Bot</h3>
                      <p className="text-xs sm:text-sm text-gray-400">Phân tích chỉ báo kỹ thuật</p>
                    </div>
                  </div>
                  
                  <div className="space-y-3 sm:space-y-4">
                    <div className="bg-slate-800/50 rounded-xl p-4 border-l-4 border-blue-500">
                      <div className="flex justify-between items-center mb-2">
                        <span className="font-semibold text-blue-400 text-sm">📅 Khung D1 (Daily)</span>
                        <span className={`font-bold px-2 sm:px-3 py-1 rounded-full text-xs ${
                          result.logic_analysis.trend_D1 === 'TĂNG' 
                            ? 'bg-green-500/20 text-green-400' 
                            : result.logic_analysis.trend_D1 === 'GIẢM'
                            ? 'bg-red-500/20 text-red-400'
                            : 'bg-gray-500/20 text-gray-400'
                        }`}>
                          {result.logic_analysis.trend_D1}
                        </span>
                      </div>
                      <p className="text-xs sm:text-sm text-gray-300">{result.logic_analysis.trend_D1_detail}</p>
                    </div>

                    <div className="bg-slate-800/50 rounded-xl p-4 border-l-4 border-purple-500">
                      <div className="flex justify-between items-center mb-2">
                        <span className="font-semibold text-purple-400 text-sm">🕐 Khung H4 (4 Hours)</span>
                        <span className={`font-bold px-2 sm:px-3 py-1 rounded-full text-xs ${
                          result.logic_analysis.trend_H4 === 'TĂNG' 
                            ? 'bg-green-500/20 text-green-400' 
                            : result.logic_analysis.trend_H4 === 'GIẢM'
                            ? 'bg-red-500/20 text-red-400'
                            : 'bg-gray-500/20 text-gray-400'
                        }`}>
                          {result.logic_analysis.trend_H4}
                        </span>
                      </div>
                      <p className="text-xs sm:text-sm text-gray-300">{result.logic_analysis.trend_H4_detail}</p>
                    </div>

                    <div className="bg-slate-800/50 rounded-xl p-4 border-l-4 border-indigo-500">
                      <div className="flex justify-between items-center mb-2">
                        <span className="font-semibold text-indigo-400 text-sm">⏱️ Khung H1 (1 Hour)</span>
                        <span className={`font-bold px-2 sm:px-3 py-1 rounded-full text-xs ${
                          result.logic_analysis.trend_H1 === 'TĂNG' 
                            ? 'bg-green-500/20 text-green-400' 
                            : result.logic_analysis.trend_H1 === 'GIẢM'
                            ? 'bg-red-500/20 text-red-400'
                            : 'bg-gray-500/20 text-gray-400'
                        }`}>
                          {result.logic_analysis.trend_H1}
                        </span>
                      </div>
                      <p className="text-xs sm:text-sm text-gray-300">{result.logic_analysis.trend_H1_detail}</p>
                    </div>

                    <div className="bg-slate-800/50 rounded-xl p-4 border-l-4 border-yellow-500">
                      <div className="flex justify-between items-center mb-2">
                        <span className="font-semibold text-yellow-400 text-sm">⏲️ Khung M30 (30 Minutes)</span>
                        <span className={`font-bold px-2 sm:px-3 py-1 rounded-full text-xs ${
                          result.logic_analysis.signal_M30 === 'MUA' 
                            ? 'bg-green-500/20 text-green-400' 
                            : result.logic_analysis.signal_M30 === 'BÁN'
                            ? 'bg-red-500/20 text-red-400'
                            : 'bg-yellow-500/20 text-yellow-400'
                        }`}>
                          {result.logic_analysis.signal_M30}
                        </span>
                      </div>
                      <p className="text-xs sm:text-sm text-gray-300">{result.logic_analysis.signal_M30_detail}</p>
                    </div>

                    <div className="bg-slate-800/50 rounded-xl p-4 border-l-4 border-green-500">
                      <div className="flex justify-between items-center mb-2">
                        <span className="font-semibold text-green-400 text-sm">⚡ Khung M15 (15 Minutes)</span>
                        <span className={`font-bold px-2 sm:px-3 py-1 rounded-full text-xs ${
                          result.logic_analysis.signal_M15 === 'MUA' 
                            ? 'bg-green-500/20 text-green-400' 
                            : result.logic_analysis.signal_M15 === 'BÁN'
                            ? 'bg-red-500/20 text-red-400'
                            : 'bg-yellow-500/20 text-yellow-400'
                        }`}>
                          {result.logic_analysis.signal_M15}
                        </span>
                      </div>
                      <p className="text-xs sm:text-sm text-gray-300">{result.logic_analysis.reason}</p>
                    </div>

                    {/* Advanced Indicators */}
                    <div className="bg-gradient-to-br from-slate-800/70 to-slate-700/50 rounded-xl p-4 border border-cyan-500/30 mt-3 sm:mt-4">
                      <h4 className="font-semibold text-cyan-400 mb-3 flex items-center text-sm">
                        <span className="mr-2">📊</span> Chỉ báo nâng cao:
                      </h4>
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 sm:gap-3 text-xs">
                        {/* ADX Indicators */}
                        {result.logic_analysis.indicators?.D1_ADX && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600">
                            <span className="text-gray-400">D1 ADX:</span>
                            <span className="text-cyan-300 font-bold ml-2">
                              {result.logic_analysis.indicators.D1_ADX?.toFixed(2)} {result.logic_analysis.indicators.D1_ADX > 25 ? '💪' : result.logic_analysis.indicators.D1_ADX < 20 ? '💤' : '➡️'}
                            </span>
                          </div>
                        )}
                        {result.logic_analysis.indicators?.H4_ADX && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600">
                            <span className="text-gray-400">H4 ADX:</span>
                            <span className="text-cyan-300 font-bold ml-2">
                              {result.logic_analysis.indicators.H4_ADX?.toFixed(2)} {result.logic_analysis.indicators.H4_ADX > 25 ? '💪' : result.logic_analysis.indicators.H4_ADX < 20 ? '💤' : '➡️'}
                            </span>
                          </div>
                        )}
                        {result.logic_analysis.indicators?.H1_ADX && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600">
                            <span className="text-gray-400">H1 ADX:</span>
                            <span className="text-cyan-300 font-bold ml-2">
                              {result.logic_analysis.indicators.H1_ADX?.toFixed(2)} {result.logic_analysis.indicators.H1_ADX > 25 ? '💪' : result.logic_analysis.indicators.H1_ADX < 20 ? '💤' : '➡️'}
                            </span>
                          </div>
                        )}
                        {result.logic_analysis.indicators?.M15_ADX && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600">
                            <span className="text-gray-400">M15 ADX:</span>
                            <span className="text-cyan-300 font-bold ml-2">
                              {result.logic_analysis.indicators.M15_ADX?.toFixed(2)} {result.logic_analysis.indicators.M15_ADX > 25 ? '💪' : result.logic_analysis.indicators.M15_ADX < 20 ? '💤' : '➡️'}
                            </span>
                          </div>
                        )}

                        {/* Bollinger Bands M30 */}
                        {result.logic_analysis.indicators?.M30_BB_Upper && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600 col-span-1 sm:col-span-2">
                            <span className="text-gray-400">M30 Bollinger Bands:</span>
                            <div className="text-xs mt-1">
                              <span className="text-red-300">U: {formatPrice(result.logic_analysis.indicators.M30_BB_Upper)}</span>
                              {' | '}
                              <span className="text-blue-300">M: {formatPrice(result.logic_analysis.indicators.M30_BB_Middle)}</span>
                              {' | '}
                              <span className="text-green-300">L: {formatPrice(result.logic_analysis.indicators.M30_BB_Lower)}</span>
                            </div>
                          </div>
                        )}

                        {/* Stochastic RSI M30 */}
                        {result.logic_analysis.indicators?.M30_StochK && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600 col-span-1 sm:col-span-2">
                            <span className="text-gray-400">M30 Stochastic RSI:</span>
                            <span className="text-purple-300 font-bold ml-2">
                              K: {result.logic_analysis.indicators.M30_StochK?.toFixed(2)} | D: {result.logic_analysis.indicators.M30_StochD?.toFixed(2)}
                            </span>
                          </div>
                        )}

                        {/* Pivot Points */}
                        {result.logic_analysis.indicators?.D1_Pivot && (
                          <div className="bg-slate-800/40 p-2 rounded border border-slate-600 col-span-1 sm:col-span-2">
                            <span className="text-gray-400">D1 Pivot Points:</span>
                            <div className="text-xs mt-1">
                              <span className="text-red-300">R2: {formatPrice(result.logic_analysis.indicators.D1_R2)}</span>
                              {' | '}
                              <span className="text-orange-300">R1: {formatPrice(result.logic_analysis.indicators.D1_R1)}</span>
                              {' | '}
                              <span className="text-white">P: {formatPrice(result.logic_analysis.indicators.D1_Pivot)}</span>
                              {' | '}
                              <span className="text-cyan-300">S1: {formatPrice(result.logic_analysis.indicators.D1_S1)}</span>
                              {' | '}
                              <span className="text-blue-300">S2: {formatPrice(result.logic_analysis.indicators.D1_S2)}</span>
                            </div>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                </div>

                {/* Vision Analysis */}
                <div className="bg-gradient-to-br from-purple-900/50 to-slate-800/50 backdrop-blur-xl rounded-2xl shadow-2xl p-6 sm:p-8 border border-purple-500/30">
                  <div className="flex items-center mb-4 sm:mb-6">
                    <div className="w-10 sm:w-12 h-10 sm:h-12 bg-gradient-to-br from-purple-500 to-pink-500 rounded-xl flex items-center justify-center mr-3 sm:mr-4 shadow-lg">
                      <span className="text-xl sm:text-2xl">👁️</span>
                    </div>
                    <div>
                      <h3 className="text-lg sm:text-2xl font-bold text-white">Vision Bot</h3>
                      <p className="text-xs sm:text-sm text-gray-400">Phân tích biểu đồ bằng AI</p>
                    </div>
                  </div>
                  
                  <div className="bg-gradient-to-br from-slate-800/80 to-purple-900/30 rounded-xl p-4 sm:p-6 border border-purple-500/20">
                    <div className="flex items-start">
                      <div className="flex-shrink-0 mr-3 sm:mr-4">
                        <div className="w-8 sm:w-10 h-8 sm:h-10 bg-gradient-to-br from-purple-500 to-pink-500 rounded-lg flex items-center justify-center">
                          <svg className="w-5 sm:w-6 h-5 sm:h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                          </svg>
                        </div>
                      </div>
                      <div className="flex-1">
                        <p className="text-xs sm:text-sm text-gray-200 leading-relaxed whitespace-pre-line mb-4">
                          {result.vision_analysis}
                        </p>
                        
                        {/* Hiển thị biểu đồ M15 với Entry/SL/TP */}
                        {result.charts && result.charts.M15 && (
                          <div className="mt-6">
                            <h4 className="text-sm font-semibold text-purple-300 mb-3">
                              📊 Biểu Đồ M15 với Entry/SL/TP
                            </h4>
                            <div className="bg-slate-900/50 rounded-lg p-4 border border-purple-500/30">
                              <img 
                                src={result.charts.M15} 
                                alt="M15 Chart with Entry, Stop Loss, Take Profit"
                                className="w-full rounded-lg"
                              />
                              <div className="mt-3 flex flex-wrap gap-2 text-xs">
                                <div className="flex items-center gap-1">
                                  <div className="w-3 h-0.5 bg-blue-500"></div>
                                  <span className="text-blue-400">Entry: {formatPrice(result.entry_price)}</span>
                                </div>
                                <div className="flex items-center gap-1">
                                  <div className="w-3 h-0.5 bg-red-500"></div>
                                  <span className="text-red-400">SL: {formatPrice(result.stop_loss)}</span>
                                </div>
                                <div className="flex items-center gap-1">
                                  <div className="w-3 h-0.5 bg-green-500"></div>
                                  <span className="text-green-400">TP: {formatPrice(result.take_profit)}</span>
                                </div>
                              </div>
                            </div>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                </div>

                {/* Disclaimer */}
                <div className="bg-yellow-500/10 backdrop-blur-xl border border-yellow-500/30 rounded-xl p-4">
                  <div className="flex items-start">
                    <svg className="w-5 sm:w-6 h-5 sm:h-6 text-yellow-500 mr-3 flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                    </svg>
                    <div className="text-left">
                      <h4 className="text-yellow-400 font-semibold mb-1 text-xs sm:text-sm">⚠️ Lưu ý</h4>
                      <p className="text-gray-300 text-xs">
                        Đây chỉ là công cụ hỗ trợ. <strong>KHÔNG PHẢI lời khuyên đầu tư.</strong> Hãy quản lý rủi ro khi tham gia giao dịch.
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </main>
  )
}
