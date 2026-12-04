import axios from 'axios'

// All requests go to /api (Vite proxy in dev, nginx in prod).
export const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api',
  timeout: 60_000,
})

// Normalise backend errors: { error: { message, extra } }
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const message =
      error.response?.data?.error?.message || error.message || 'Unexpected error'
    return Promise.reject(Object.assign(new Error(message), { cause: error }))
  },
)
