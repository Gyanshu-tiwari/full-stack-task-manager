/**
 * token.js
 * Helper functions for storing, retrieving, and removing
 * the JWT access token from localStorage.
 */

const TOKEN_KEY = "access_token";

/** Save the token to localStorage */
export const saveToken = (token) => {
  localStorage.setItem(TOKEN_KEY, token);
};

/** Retrieve the token from localStorage (null if not found) */
export const getToken = () => {
  return localStorage.getItem(TOKEN_KEY);
};

/** Remove the token from localStorage (logout) */
export const removeToken = () => {
  localStorage.removeItem(TOKEN_KEY);
};

/** Returns true if a token currently exists */
export const isAuthenticated = () => {
  return !!getToken();
};
