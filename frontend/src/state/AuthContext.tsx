import React, { createContext, useContext, useEffect, useMemo, useState } from "react";

import { apiClient, setAuthTokens, clearAuthTokens, getStoredTokens } from "../utils/apiClient";

export interface User {
  id: number;
  username: string;
  email: string;
  phone?: string;
  role: string;
  is_verified: boolean;
  rating: number;
}

interface AuthContextValue {
  user: User | null;
  loading: boolean;
  isAuthenticated: boolean;
  login: (params: { email: string; password: string }) => Promise<void>;
  register: (params: {
    username: string;
    email: string;
    phone?: string;
    role: string;
    password: string;
  }) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const tokens = getStoredTokens();
    if (!tokens) {
      setLoading(false);
      return;
    }
    setAuthTokens(tokens.access, tokens.refresh);

    apiClient
      .get<User>("/api/auth/me/")
      .then((res) => setUser(res.data))
      .finally(() => setLoading(false));
  }, []);

  const login: AuthContextValue["login"] = async ({ email, password }) => {
    const tokenRes = await apiClient.post("/api/auth/token/", { username: email, password });
    const { access, refresh } = tokenRes.data as { access: string; refresh: string };
    setAuthTokens(access, refresh);

    const meRes = await apiClient.get<User>("/api/auth/me/");
    setUser(meRes.data);
  };

  const register: AuthContextValue["register"] = async (params) => {
    await apiClient.post("/api/auth/register/", params);
    await login({ email: params.email, password: params.password });
  };

  const logout = () => {
    clearAuthTokens();
    setUser(null);
  };

  const value = useMemo<AuthContextValue>(
    () => ({ user, loading, isAuthenticated: !!user, login, register, logout }),
    [user, loading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = (): AuthContextValue => {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used within AuthProvider");
  }
  return ctx;
};
