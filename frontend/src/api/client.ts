import axios from 'axios';

const client = axios.create({
  headers: { 'Content-Type': 'application/json' },
  timeout: 300000, // 5 min — AI processing for all 15 leads can take time
});

client.interceptors.response.use(
  response => response,
  error => {
    if (error.response) {
      const detail = error.response.data?.detail;
      const message = typeof detail === 'string' ? detail : error.response.statusText;
      return Promise.reject(new Error(message));
    }
    if (error.code === 'ECONNABORTED') {
      return Promise.reject(new Error('Request timed out. The server may still be processing.'));
    }
    return Promise.reject(new Error('Network error — is the backend running on port 8000?'));
  },
);

export default client;
