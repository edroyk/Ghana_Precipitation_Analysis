import { create } from 'zustand'
import { persist } from 'zustand/middleware'

export interface User {
  id: number
  email: string
  username: string
  full_name?: string
  role: 'admin' | 'observer'
  station_id?: number
  is_active: boolean
  created_at: string
}

export interface Station {
  id: number
  icao_code: string
  name: string
  location?: string
  latitude?: number
  longitude?: number
  elevation?: number
  is_active: boolean
  created_at: string
}

interface AuthState {
  user: User | null
  token: string | null
  setUser: (user: User) => void
  setToken: (token: string) => void
  logout: () => void
}

interface AppState {
  currentStation: Station | null
  setCurrentStation: (station: Station | null) => void
  theme: 'light' | 'dark'
  toggleTheme: () => void
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      user: null,
      token: null,
      setUser: (user) => set({ user }),
      setToken: (token) => set({ token }),
      logout: () => {
        localStorage.removeItem('token')
        localStorage.removeItem('user')
        set({ user: null, token: null })
      },
    }),
    {
      name: 'auth-storage',
    }
  )
)

export const useAppStore = create<AppState>()(
  persist(
    (set) => ({
      currentStation: null,
      setCurrentStation: (station) => set({ currentStation: station }),
      theme: 'light',
      toggleTheme: () =>
        set((state) => ({
          theme: state.theme === 'light' ? 'dark' : 'light',
        })),
    }),
    {
      name: 'app-storage',
    }
  )
)
