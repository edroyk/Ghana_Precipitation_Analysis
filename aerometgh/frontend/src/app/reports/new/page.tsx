'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import { useAuthStore } from '@/lib/store'
import Navbar from '@/components/Navbar'
import api from '@/lib/api'
import toast from 'react-hot-toast'
import { Copy, Save, CheckCircle } from 'lucide-react'

interface ReportFormData {
  report_date: string
  report_time: string
  report_type: string
  wind: string
  visibility: string
  weather: string
  cloud_1: string
  cloud_2: string
  cloud_3: string
  temperature: string
  dewpoint: string
  qnh: string
  remarks: string
}

const TIME_OPTIONS = Array.from({ length: 24 }, (_, i) => {
  const hour = i.toString().padStart(2, '0')
  return `${hour}00Z`
})

export default function NewReportPage() {
  const router = useRouter()
  const { user } = useAuthStore()
  const [loading, setLoading] = useState(false)
  const [lastReport, setLastReport] = useState<any>(null)
  const [formData, setFormData] = useState<ReportFormData>({
    report_date: new Date().toISOString().split('T')[0],
    report_time: '0000Z',
    report_type: 'METAR',
    wind: '',
    visibility: '',
    weather: '',
    cloud_1: '',
    cloud_2: '',
    cloud_3: '',
    temperature: '',
    dewpoint: '',
    qnh: '',
    remarks: '',
  })
  const [errors, setErrors] = useState<Record<string, string>>({})

  useEffect(() => {
    if (!user) {
      router.push('/login')
    }
  }, [user, router])

  const validateField = (name: string, value: string): string | null => {
    switch (name) {
      case 'wind':
        if (value && !/^(VRB|\d{3})\d{2,3}(G\d{2,3})?KT$/.test(value)) {
          return 'Invalid wind format (e.g., 22010KT or 27015G25KT)'
        }
        break
      case 'visibility':
        if (value && value !== 'CAVOK' && !/^\d{4}$/.test(value)) {
          return 'Invalid visibility format (e.g., 8000 or CAVOK)'
        }
        break
      case 'cloud_1':
      case 'cloud_2':
      case 'cloud_3':
        if (value && !/^(FEW|SCT|BKN|OVC)\d{3}$/.test(value)) {
          return 'Invalid cloud format (e.g., SCT022)'
        }
        break
      case 'qnh':
        const qnh = parseInt(value)
        if (value && (isNaN(qnh) || qnh < 900 || qnh > 1100)) {
          return 'QNH must be between 900 and 1100'
        }
        break
    }
    return null
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target
    setFormData({ ...formData, [name]: value })

    // Validate on change
    const error = validateField(name, value)
    setErrors({ ...errors, [name]: error || '' })
  }

  const copyLastEntry = async () => {
    try {
      const { data } = await api.get('/api/reports/', {
        params: {
          station_id: user?.station_id,
          limit: 1,
        },
      })

      if (data.length > 0) {
        const last = data[0]
        setFormData({
          ...formData,
          wind: last.wind || '',
          visibility: last.visibility || '',
          weather: last.weather || '',
          cloud_1: last.cloud_1 || '',
          cloud_2: last.cloud_2 || '',
          cloud_3: last.cloud_3 || '',
          temperature: last.temperature?.toString() || '',
          dewpoint: last.dewpoint?.toString() || '',
          qnh: last.qnh?.toString() || '',
        })
        toast.success('Last entry copied!')
      } else {
        toast.error('No previous entries found')
      }
    } catch (error) {
      toast.error('Failed to copy last entry')
    }
  }

  const validateForm = (): boolean => {
    const newErrors: Record<string, string> = {}
    
    Object.entries(formData).forEach(([key, value]) => {
      const error = validateField(key, value)
      if (error) {
        newErrors[key] = error
      }
    })

    setErrors(newErrors)
    return Object.keys(newErrors).length === 0
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!validateForm()) {
      toast.error('Please fix the errors before submitting')
      return
    }

    setLoading(true)

    try {
      const reportData = {
        station_id: user?.station_id,
        report_date: formData.report_date + 'T00:00:00Z',
        report_time: formData.report_time,
        report_type: formData.report_type,
        wind: formData.wind || null,
        visibility: formData.visibility || null,
        weather: formData.weather || null,
        cloud_1: formData.cloud_1 || null,
        cloud_2: formData.cloud_2 || null,
        cloud_3: formData.cloud_3 || null,
        temperature: formData.temperature ? parseInt(formData.temperature) : null,
        dewpoint: formData.dewpoint ? parseInt(formData.dewpoint) : null,
        qnh: formData.qnh ? parseInt(formData.qnh) : null,
        remarks: formData.remarks || null,
      }

      await api.post('/api/reports/', reportData)
      toast.success('Report submitted successfully!')
      router.push('/reports')
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Failed to submit report')
    } finally {
      setLoading(false)
    }
  }

  if (!user) return null

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <Navbar />

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8 flex justify-between items-center">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
              New METAR Report
            </h1>
            <p className="text-gray-600 dark:text-gray-400 mt-2">
              Observer: {user.full_name || user.username}
            </p>
          </div>
          <button
            type="button"
            onClick={copyLastEntry}
            className="flex items-center space-x-2 px-4 py-2 bg-gray-200 dark:bg-gray-700 hover:bg-gray-300 dark:hover:bg-gray-600 rounded-lg transition-colors"
          >
            <Copy className="w-4 h-4" />
            <span>Copy Last Entry</span>
          </button>
        </div>

        <form onSubmit={handleSubmit} className="bg-white dark:bg-gray-800 rounded-lg shadow p-6 space-y-6">
          {/* Date and Time */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Date *
              </label>
              <input
                type="date"
                name="report_date"
                required
                value={formData.report_date}
                onChange={handleChange}
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Time (Z) *
              </label>
              <select
                name="report_time"
                required
                value={formData.report_time}
                onChange={handleChange}
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-blue-500"
              >
                {TIME_OPTIONS.map((time) => (
                  <option key={time} value={time}>
                    {time}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Report Type *
              </label>
              <select
                name="report_type"
                required
                value={formData.report_type}
                onChange={handleChange}
                className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-blue-500"
              >
                <option value="METAR">METAR</option>
                <option value="SPECI">SPECI</option>
              </select>
            </div>
          </div>

          {/* Weather Data */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <InputField
              label="Wind (e.g., 22010KT)"
              name="wind"
              value={formData.wind}
              onChange={handleChange}
              error={errors.wind}
              placeholder="22010KT"
            />

            <InputField
              label="Visibility (e.g., 8000, CAVOK)"
              name="visibility"
              value={formData.visibility}
              onChange={handleChange}
              error={errors.visibility}
              placeholder="8000 or CAVOK"
            />

            <InputField
              label="Weather (e.g., -RA, TSRA)"
              name="weather"
              value={formData.weather}
              onChange={handleChange}
              placeholder="-RA"
            />

            <InputField
              label="Cloud 1 (e.g., SCT022)"
              name="cloud_1"
              value={formData.cloud_1}
              onChange={handleChange}
              error={errors.cloud_1}
              placeholder="SCT022"
            />

            <InputField
              label="Cloud 2"
              name="cloud_2"
              value={formData.cloud_2}
              onChange={handleChange}
              error={errors.cloud_2}
              placeholder="FEW011"
            />

            <InputField
              label="Cloud 3"
              name="cloud_3"
              value={formData.cloud_3}
              onChange={handleChange}
              error={errors.cloud_3}
              placeholder="BKN080"
            />

            <InputField
              label="Temperature (°C)"
              name="temperature"
              type="number"
              value={formData.temperature}
              onChange={handleChange}
              placeholder="25"
            />

            <InputField
              label="Dewpoint (°C)"
              name="dewpoint"
              type="number"
              value={formData.dewpoint}
              onChange={handleChange}
              placeholder="22"
            />

            <InputField
              label="QNH (hPa)"
              name="qnh"
              type="number"
              value={formData.qnh}
              onChange={handleChange}
              error={errors.qnh}
              placeholder="1013"
            />
          </div>

          {/* Remarks */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Remarks (Optional)
            </label>
            <textarea
              name="remarks"
              value={formData.remarks}
              onChange={handleChange}
              rows={3}
              className="w-full px-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2 focus:ring-blue-500"
              placeholder="Additional remarks..."
            />
          </div>

          {/* Submit Buttons */}
          <div className="flex justify-end space-x-4">
            <button
              type="button"
              onClick={() => router.push('/reports')}
              className="px-6 py-2 border border-gray-300 dark:border-gray-600 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex items-center space-x-2 px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition-colors disabled:opacity-50"
            >
              <Save className="w-4 h-4" />
              <span>{loading ? 'Submitting...' : 'Submit Report'}</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

function InputField({
  label,
  name,
  value,
  onChange,
  error,
  type = 'text',
  placeholder,
}: {
  label: string
  name: string
  value: string
  onChange: (e: React.ChangeEvent<HTMLInputElement>) => void
  error?: string
  type?: string
  placeholder?: string
}) {
  return (
    <div>
      <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
        {label}
      </label>
      <input
        type={type}
        name={name}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        className={`w-full px-4 py-2 rounded-lg border ${
          error
            ? 'border-red-500 focus:ring-red-500'
            : 'border-gray-300 dark:border-gray-600 focus:ring-blue-500'
        } bg-white dark:bg-gray-700 text-gray-900 dark:text-white focus:ring-2`}
      />
      {error && <p className="mt-1 text-sm text-red-600 dark:text-red-400">{error}</p>}
    </div>
  )
}
