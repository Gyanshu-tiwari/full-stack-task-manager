/**
 * AuthProvider.jsx
 * Provides global authentication state via AuthContext.
 * Wrap your app with <AuthProvider> in main.jsx / App.jsx.
 */

import { useState, useCallback } from "react";
import { AuthContext } from "./AuthContext";
import { saveToken, removeToken, isAuthenticated } from "../utils/token";

const AuthProvider = ({ children }) => {
  // Initialise from localStorage so page refreshes keep the session alive
  const [loggedIn, setLoggedIn] = useState(isAuthenticated());

  /** Call after a successful /auth/login response */
  const login = useCallback((token) => {
    saveToken(token);
    setLoggedIn(true);
  }, []);

  /** Call on logout */
  const logout = useCallback(() => {
    removeToken();
    setLoggedIn(false);
  }, []);

  return (
    <AuthContext.Provider value={{ loggedIn, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

export default AuthProvider;
