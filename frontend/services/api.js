import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 10000,
});

// Attach token to headers
api.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const getInstrumentData = async () => {
  const response = await api.get('/instrument_data/');
  return response.data;
};

export const getSessions = async () => {
  const response = await api.get('/surgery_sessions/');
  return response.data;
};

export const loginUser = async (email, password) => {
  const response = await api.post('/auth/login/', { email, password });
  return response.data;
};
