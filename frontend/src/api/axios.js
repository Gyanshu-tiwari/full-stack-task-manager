/**
 * axios.js
 * Creates and exports a pre-configured Axios instance.
 * An interceptor automatically attaches the JWT token
 * from localStorage to every outgoing request.
 */

import axios from "axios";
import { getToken } from "../utils/token";

// Base URL for all API calls
const API_BASE_URL = "http://localhost:8000/api/v1";

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// --- Request Interceptor ---
// Runs before every request; injects the Bearer token if available.
apiClient.interceptors.request.use(
  (config) => {
    const token = getToken();
    if (token) {
      config.headers["Authorization"] = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// --- Response Interceptor ---
// Centralised error handling (e.g. log 401 / 403).
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    // You can add global error handling here (e.g. redirect on 401)
    return Promise.reject(error);
  }
);

export default apiClient;
