import axios from 'axios'

const api = axios.create({ baseURL: '/api' })

export function fetchMovies(page = 1, pageSize = 20, search = '') {
  return api.get('/movies', { params: { page, page_size: pageSize, search } })
}

export function fetchDashboard() {
  return api.get('/stats/dashboard')
}

export default api
