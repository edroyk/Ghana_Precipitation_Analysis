'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useAuthStore } from '@/lib/store'
import Navbar from '@/components/Navbar'
import NotificationBar from '@/components/NotificationBar'
import api from '@/lib/api'
import { FileText, AlertTriangle, CheckCircle, Clock, Plus } from 'lucide-react'

interface DashboardStats {
  submitted_count: number
  pending_count: number
  missed_count: number
  completion_rate: number
  week_number: number
}

export default function DashboardPage() {
  const router = useRouter()
  const { user } = useAuthStore()
  const [currentWeek, setCurrentWeek] = useState(1)
  const [stats, setStats] = useState<DashboardStats | null>(null)
  const [loading, setLoading] = useState(true)

  const currentDate = new Date()
  const currentMonth = currentDate.toLocaleString('default', { month: 'long' })
  const currentYear = currentDate.getFullYear()

  useEffect(() => {
    if (!user) {
      router.push('/login')
      return
    }
    
    // Calculate current week based on day of month
    const day = currentDate.getDate()
    const week = day <= 7 ? 1 : day <= 14 ? 2 : day <= 21 ? 3 : 4
    setCurrentWeek(week)
    
    fetchStats(week)
  }, [user, router])

  const fetchStats = async (week: number) => {
    setLoading(true)
    try {
      const { data } = await api.get('/api/reports/dashboard/stats', {
        params: {
          year: currentYear,
          month: currentDate.getMonth() + 1,
          week: week,
        },
      })
      setStats(data)
    } catch (error) {
      console.error('Failed to fetch stats:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleWeekChange = (week: number) => {
    setCurrentWeek(week)
    fetchStats(week)
  }

  if (!user) return null

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <Navbar />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <NotificationBar />

        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
            Dashboard
          </h1>
          <p className="text-gray-600 dark:text-gray-400 mt-2">
            {currentMonth} {currentYear}
          </p>
        </div>

        {/* Week Tabs */}
        <div className="mb-8">
          <div className="border-b border-gray-200 dark:border-gray-700">
            <nav className="-mb-px flex space-x-8">
              {[1, 2, 3, 4].map((week) => (
                <button
                  key={week}
                  onClick={() => handleWeekChange(week)}
                  className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${
                    currentWeek === week
                      ? 'border-blue-600 text-blue-600 dark:text-blue-400'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 dark:text-gray-400 dark:hover:text-gray-300'
                  }`}
                >
                  Week {week}
                </button>
              ))}
            </nav>
          </div>
        </div>

        {loading ? (
          <div className="text-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          </div>
        ) : (
          <>
            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
              <StatCard
                title="Submitted Reports"
                value={stats?.submitted_count || 0}
                icon={CheckCircle}
                color="green"
              />
              <StatCard
                title="Pending Reports"
                value={stats?.pending_count || 0}
                icon={Clock}
                color="yellow"
              />
              <StatCard
                title="Missed Reports"
                value={stats?.missed_count || 0}
                icon={AlertTriangle}
                color="red"
              />
              <StatCard
                title="Completion Rate"
                value={`${stats?.completion_rate.toFixed(1) || 0}%`}
                icon={FileText}
                color="blue"
              />
            </div>

            {/* Progress Bar */}
            <div className="bg-white dark:bg-gray-800 rounded-lg shadow p-6 mb-8">
              <div className="flex justify-between items-center mb-2">
                <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                  Week {currentWeek} Completion Progress
                </h3>
                <span className="text-sm font-medium text-gray-600 dark:text-gray-400">
                  {stats?.completion_rate.toFixed(1)}%
                </span>
              </div>
              <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-4">
                <div
                  className="bg-blue-600 h-4 rounded-full transition-all duration-500"
                  style={{ width: `${stats?.completion_rate || 0}%` }}
                ></div>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <ActionCard
                title="New METAR Report"
                description="Create a new METAR observation report"
                icon={Plus}
                onClick={() => router.push('/reports/new')}
              />
              <ActionCard
                title="View All Reports"
                description="View and manage all submitted reports"
                icon={FileText}
                onClick={() => router.push('/reports')}
              />
            </div>
          </>
        )}
      </div>
    </div>
  )
}

function StatCard({
  title,
  value,
  icon: Icon,
  color,
}: {
  title: string
  value: number | string
  icon: any
  color: 'green' | 'yellow' | 'red' | 'blue'
}) {
  const colorClasses = {
    green: 'bg-green-50 dark:bg-green-900/20 text-green-600 dark:text-green-400',
    yellow: 'bg-yellow-50 dark:bg-yellow-900/20 text-yellow-600 dark:text-yellow-400',
    red: 'bg-red-50 dark:bg-red-900/20 text-red-600 dark:text-red-400',
    blue: 'bg-blue-50 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400',
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-gray-600 dark:text-gray-400">
            {title}
          </p>
          <p className="text-3xl font-bold text-gray-900 dark:text-white mt-2">
            {value}
          </p>
        </div>
        <div className={`p-3 rounded-full ${colorClasses[color]}`}>
          <Icon className="w-6 h-6" />
        </div>
      </div>
    </div>
  )
}

function ActionCard({
  title,
  description,
  icon: Icon,
  onClick,
}: {
  title: string
  description: string
  icon: any
  onClick: () => void
}) {
  return (
    <button
      onClick={onClick}
      className="bg-white dark:bg-gray-800 rounded-lg shadow p-6 text-left hover:shadow-lg transition-shadow"
    >
      <div className="flex items-start space-x-4">
        <div className="bg-blue-50 dark:bg-blue-900/20 p-3 rounded-lg">
          <Icon className="w-6 h-6 text-blue-600 dark:text-blue-400" />
        </div>
        <div>
          <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
            {title}
          </h3>
          <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">
            {description}
          </p>
        </div>
      </div>
    </button>
  )
}
