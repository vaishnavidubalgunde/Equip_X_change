import axios, { AxiosError } from "axios";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

let accessToken: string | null = null;
let refreshToken: string | null = null;

const ACCESS_KEY = "equipxchange_access";
const REFRESH_KEY = "equipxchange_refresh";

export function setAuthTokens(access: string, refresh: string) {
  accessToken = access;
  refreshToken = refresh;
  localStorage.setItem(ACCESS_KEY, access);
  localStorage.setItem(REFRESH_KEY, refresh);
}

export function clearAuthTokens() {
  accessToken = null;
  refreshToken = null;
  localStorage.removeItem(ACCESS_KEY);
  localStorage.removeItem(REFRESH_KEY);
}

export function getStoredTokens(): { access: string; refresh: string } | null {
  const access = localStorage.getItem(ACCESS_KEY);
  const refresh = localStorage.getItem(REFRESH_KEY);
  if (!access || !refresh) return null;
  return { access, refresh };
}

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  withCredentials: true,
});

apiClient.interceptors.request.use((config) => {
  if (!accessToken) {
    const stored = getStoredTokens();
    if (stored) {
      accessToken = stored.access;
      refreshToken = stored.refresh;
    }
  }
  if (accessToken && !config.headers?.Authorization) {
    config.headers = config.headers || {};
    config.headers.Authorization = `Bearer ${accessToken}`;
  }
  return config;
});

let isRefreshing = false;
let refreshQueue: Array<(token: string | null) => void> = [];

function enqueueRefresh(cb: (token: string | null) => void) {
  refreshQueue.push(cb);
}

function resolveQueue(token: string | null) {
  refreshQueue.forEach((cb) => cb(token));
  refreshQueue = [];
}

async function performRefresh(): Promise<string | null> {
  if (isRefreshing) {
    return new Promise((resolve) => enqueueRefresh(resolve));
  }
  isRefreshing = true;

  try {
    if (!refreshToken) {
      const stored = getStoredTokens();
      refreshToken = stored?.refresh ?? null;
    }
    if (!refreshToken) {
      clearAuthTokens();
      resolveQueue(null);
      return null;
    }

    const res = await axios.post(
      `${API_BASE_URL}/api/auth/token/refresh/`,
      { refresh: refreshToken }
    );
    const newAccess = res.data.access as string;
    accessToken = newAccess;
    localStorage.setItem(ACCESS_KEY, newAccess);
    resolveQueue(newAccess);
    return newAccess;
  } catch (e) {
    clearAuthTokens();
    resolveQueue(null);
    return null;
  } finally {
    isRefreshing = false;
  }
}

apiClient.interceptors.response.use(
  (res) => res,
  async (error: AxiosError) => {
    if (error.response?.status !== 401) {
      throw error;
    }

    const originalConfig = error.config;
    if (!originalConfig) throw error;

    const newToken = await performRefresh();
    if (!newToken) {
      window.location.href = "/login";
      throw error;
    }

    originalConfig.headers = originalConfig.headers || {};
    originalConfig.headers.Authorization = `Bearer ${newToken}`;
    return apiClient.request(originalConfig);
  }
);
