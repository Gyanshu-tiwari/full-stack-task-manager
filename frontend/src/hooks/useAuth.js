/**
 * useAuth.js
 * Custom hook that provides convenient access to AuthContext.
 * Import this instead of using `useContext(AuthContext)` directly.
 *
 * Usage:
 *   const { loggedIn, login, logout } = useAuth();
 */

import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";

const useAuth = () => {
  const context = useContext(AuthContext);

  if (!context) {
    throw new Error("useAuth must be used inside an <AuthProvider>");
  }

  return context;
};

export default useAuth;
