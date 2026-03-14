/**
 * AuthContext.jsx
 * Exports only the AuthContext object (required for fast-refresh).
 * The provider component lives in AuthProvider.jsx.
 */

import { createContext } from "react";

// The shape of the context value is:
// { loggedIn: bool, login: (token) => void, logout: () => void }
export const AuthContext = createContext(null);
