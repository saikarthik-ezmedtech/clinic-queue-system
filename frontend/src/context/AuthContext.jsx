import { createContext, useContext, useEffect, useMemo, useState } from "react";

import { fetchCurrentUser, loginUser } from "../services/authService";

const TOKEN_STORAGE_KEY = "clinic_queue_token";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [token, setToken] = useState(() => localStorage.getItem(TOKEN_STORAGE_KEY));
  const [currentUser, setCurrentUser] = useState(null);
  const [isLoadingUser, setIsLoadingUser] = useState(Boolean(token));

  useEffect(() => {
    let isActive = true;

    async function loadCurrentUser() {
      if (!token) {
        setCurrentUser(null);
        setIsLoadingUser(false);
        return;
      }

      try {
        setIsLoadingUser(true);
        const user = await fetchCurrentUser();
        if (isActive) {
          setCurrentUser(user);
        }
      } catch {
        localStorage.removeItem(TOKEN_STORAGE_KEY);
        if (isActive) {
          setToken(null);
          setCurrentUser(null);
        }
      } finally {
        if (isActive) {
          setIsLoadingUser(false);
        }
      }
    }

    loadCurrentUser();

    return () => {
      isActive = false;
    };
  }, [token]);

  async function login(credentials) {
    const tokenResponse = await loginUser(credentials);
    localStorage.setItem(TOKEN_STORAGE_KEY, tokenResponse.access_token);
    setToken(tokenResponse.access_token);
    const user = await fetchCurrentUser();
    setCurrentUser(user);
    return user;
  }

  function logout() {
    localStorage.removeItem(TOKEN_STORAGE_KEY);
    setToken(null);
    setCurrentUser(null);
  }

  const value = useMemo(
    () => ({
      token,
      currentUser,
      isAuthenticated: Boolean(token),
      isLoadingUser,
      login,
      logout,
    }),
    [token, currentUser, isLoadingUser],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);

  if (!context) {
    throw new Error("useAuth must be used inside AuthProvider");
  }

  return context;
}

