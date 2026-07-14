import axios from 'axios';

const fallbackBaseUrl = typeof window !== 'undefined' && window.location.hostname !== 'localhost'
  ? ''
  : 'http://127.0.0.1:8000';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || fallbackBaseUrl,
  timeout: 120000
});

export default api;
