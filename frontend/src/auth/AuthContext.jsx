import { createContext, useContext, useEffect, useMemo, useState } from "react";

import api from "../api/client";
import { disconnectSocket } from "../api/socket";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [token, setToken] = useState(() => localStorage.getItem("m39_token"));
  const [user, setUser] = useState(() => {
    const storedUser = localStorage.getItem("m39_user");
    return storedUser ? JSON.parse(storedUser) : null;
  });

  const login = async (username, password) => {
    const response = await api.post("/auth/login", { username, password });
    const { user, access_token } = response.data;
    setToken(access_token);
    setUser(user);
    localStorage.setItem("m39_token", access_token);
    localStorage.setItem("m39_user", JSON.stringify(user));
    return response.data;
  };

  const register = async (payload) => {
    const response = await api.post("/auth/register", payload);
    const { user, access_token } = response.data;
    setToken(access_token);
    setUser(user);
    localStorage.setItem("m39_token", access_token);
    localStorage.setItem("m39_user", JSON.stringify(user));
    return response.data;
  };

  const logout = () => {
    setToken(null);
    setUser(null);
    localStorage.removeItem("m39_token");
    localStorage.removeItem("m39_user");
    disconnectSocket();
  };

  const value = useMemo(
    () => ({ token, user, login, register, logout, isAuthenticated: !!token }),
    [token, user]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  return useContext(AuthContext);
}
