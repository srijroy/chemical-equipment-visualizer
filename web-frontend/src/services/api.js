import axios from "axios";

/* =========================
   API CONFIG
========================= */
const API_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api";

const api = axios.create({
  baseURL: API_URL,
});

/* =========================
   REQUEST INTERCEPTOR
========================= */
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("access_token");

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => Promise.reject(error)
);

/* =========================
   RESPONSE INTERCEPTOR
========================= */
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem("refresh_token");

        const response = await axios.post(
          `${API_URL}/token/refresh/`,
          { refresh: refreshToken }
        );

        const newAccessToken = response.data.access;

        localStorage.setItem("access_token", newAccessToken);

        originalRequest.headers.Authorization =
          `Bearer ${newAccessToken}`;

        return api(originalRequest);
      } catch (refreshError) {
        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");
        localStorage.removeItem("user");

        window.location.href = "/login";
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

/* =========================
   AUTH SERVICES
========================= */
export const authService = {
  login: (credentials) => api.post("/token/", credentials),

  refreshToken: (refresh) =>
    api.post("/token/refresh/", { refresh }),

  logout: () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    localStorage.removeItem("user");
    return Promise.resolve();
  },
};

/* =========================
   UPLOAD SERVICES
========================= */
export const uploadService = {
  list: () => api.get("/uploads/"),

  upload: (formData) =>
    api.post("/uploads/", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    }),

  delete: (id) => api.delete(`/uploads/${id}/`),

  preview: (id) =>
    api.get(`/uploads/${id}/preview/`),

  export: (id, format = "csv") =>
    api.get(`/exports/${id}/?format=${format}`, {
      responseType: "blob",
    }),
};

/* =========================
   DASHBOARD SERVICES
========================= */
export const dashboardService = {
  getDashboard: () => api.get("/dashboard/"),

  getEquipmentStats: () => api.get("/equipment-stats/"),
};

/* =========================
   ANALYTICS SERVICES
========================= */
export const analyticsService = {
  getAnalytics: (uploadId) =>
    api.get(`/analytics/${uploadId}/`),
};

export default api;

/* =========================
   COMPATIBILITY SERVICE
========================= */
export const dataService = {
  getUploads: uploadService.list,
  uploadCSV: uploadService.upload,
  deleteUpload: uploadService.delete,
  getUploadPreview: uploadService.preview,

  getDashboard: dashboardService.getDashboard,
  getEquipmentStats: dashboardService.getEquipmentStats,
};
