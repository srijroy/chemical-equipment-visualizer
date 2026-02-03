import React, { createContext, useState, useContext, useEffect } from "react";
import { authService } from "../services/api";

const AuthContext = createContext({});

export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    checkAuth();
  }, []);

  const checkAuth = () => {
    const token = localStorage.getItem("access_token");
    const userData = localStorage.getItem("user");

    if (token && userData) {
      try {
        setUser(JSON.parse(userData));
      } catch (e) {
        console.error("Failed to parse user data:", e);
        localStorage.removeItem("user");
      }
    }

    setLoading(false);
  };

  /* ================= LOGIN ================= */
  const login = async (credentials) => {
    try {
      setError(null);

      const response = await authService.login(credentials);

      const { access, refresh } = response.data;

      localStorage.setItem("access_token", access);
      localStorage.setItem("refresh_token", refresh);

      const username = credentials.username;

      const userData = {
        username,
        name: username,
      };

      localStorage.setItem("user", JSON.stringify(userData));
      setUser(userData);

      return { success: true, user: userData };
    } catch (err) {
      console.error("Login error:", err);

      let errorMessage = "Login failed";

      if (err.response?.status === 401) {
        errorMessage = "Invalid username or password";
      } else if (err.response?.data?.detail) {
        errorMessage = err.response.data.detail;
      } else if (err.request) {
        errorMessage = "Network error. Backend not reachable";
      }

      setError(errorMessage);
      return { success: false, error: errorMessage };
    }
  };

  /* ================= LOGOUT ================= */
  const logout = () => {
    authService.logout();
    setUser(null);
    window.location.href = "/login";
  };

  const value = {
    user,
    loading,
    error,
    login,
    logout,
    isAuthenticated: !!user,
  };

  return (
    <AuthContext.Provider value={value}>
      {!loading && children}
    </AuthContext.Provider>
  );
};

export default AuthContext;
