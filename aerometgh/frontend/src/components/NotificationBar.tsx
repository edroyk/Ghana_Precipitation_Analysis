'use client'

import { useEffect, useState } from 'react'
import { AlertCircle, X } from 'lucide-react'
import api from '@/lib/api'
import { useAuthStore } from '@/lib/store'

interface Notification {
  id: number
  title: string
  message: string
  station_id?: number
  is_active: boolean
  created_at: string
  expires_at?: string
}

export default function NotificationBar() {
  const { user } = useAuthStore()
  const [notifications, setNotifications] = useState<Notification[]>([])
  const [dismissed, setDismissed] = useState<number[]>([])

  useEffect(() => {
    if (user) {
      fetchNotifications()
    }
  }, [user])

  const fetchNotifications = async () => {
    try {
      const { data } = await api.get('/api/notifications/')
      setNotifications(data)
    } catch (error) {
      console.error('Failed to fetch notifications:', error)
    }
  }

  const handleDismiss = (id: number) => {
    setDismissed([...dismissed, id])
  }

  const activeNotifications = notifications.filter(
    (n) => !dismissed.includes(n.id)
  )

  if (activeNotifications.length === 0) return null

  return (
    <div className="space-y-2">
      {activeNotifications.map((notification) => (
        <div
          key={notification.id}
          className="bg-yellow-50 dark:bg-yellow-900/20 border-l-4 border-yellow-400 p-4"
        >
          <div className="flex items-start">
            <AlertCircle className="w-5 h-5 text-yellow-400 mt-0.5 mr-3" />
            <div className="flex-1">
              <h3 className="text-sm font-semibold text-yellow-800 dark:text-yellow-200">
                {notification.title}
              </h3>
              <p className="text-sm text-yellow-700 dark:text-yellow-300 mt-1">
                {notification.message}
              </p>
            </div>
            <button
              onClick={() => handleDismiss(notification.id)}
              className="ml-3 text-yellow-600 hover:text-yellow-800 dark:text-yellow-400 dark:hover:text-yellow-200"
            >
              <X className="w-5 h-5" />
            </button>
          </div>
        </div>
      ))}
    </div>
  )
}
