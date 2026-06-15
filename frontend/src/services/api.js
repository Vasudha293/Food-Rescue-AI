import axios from "axios";

const api = axios.create({ baseURL: "http://localhost:8000" });

// Attach JWT token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export const authAPI = {
  register: (data) => api.post("/api/auth/register", data),
  login: (email, password) => {
    const form = new URLSearchParams();
    form.append("username", email);
    form.append("password", password);
    return api.post("/api/auth/login", form);
  },
};

export const listingsAPI = {
  getAvailable: () => api.get("/api/listings/available"),
  create: (data) => api.post("/api/listings/", data),
  delete: (id) => api.delete(`/api/listings/${id}`),
};

export const donationsAPI = {
  getMatches: (listingId) => api.get(`/api/donations/match/${listingId}`),
  create: (data) => api.post("/api/donations/", data),
  updateStatus: (id, status) => api.patch(`/api/donations/${id}/status?status=${status}`),
  list: () => api.get("/api/donations/"),
};

export const predictAPI = {
  surplus: (params) => api.get("/api/predict/surplus", { params }),
  shelfLife: (params) => api.get("/api/predict/shelf-life", { params }),
  forecast: (donorId, periods = 7) => api.get(`/api/predict/forecast/${donorId}?periods=${periods}`),
};

export const impactAPI = {
  summary: () => api.get("/api/impact/summary"),
  byDonor: (id) => api.get(`/api/impact/by-donor/${id}`),
};

export const reportsAPI = {
  byStatus: () => api.get("/api/reports/donations-by-status"),
  topDonors: () => api.get("/api/reports/top-donors"),
  topNGOs: () => api.get("/api/reports/top-ngos"),
};

export const ngoAPI = {
  list: () => api.get("/api/ngos/"),
};

export default api;
