import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata = {
  title: 'Synaptic AI - AI Hybrid Analysis',
  description: 'Phân tích crypto bằng Logic Bot và Vision Bot',
}

export default function RootLayout({ children }) {
  return (
    <html lang="vi">
      <body className={inter.className}>{children}</body>
    </html>
  )
}
