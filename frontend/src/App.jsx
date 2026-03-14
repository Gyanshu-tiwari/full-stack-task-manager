/**
 * App.jsx
 * Root component — sets up React Router with:
 *  - Public routes  : /login, /register
 *  - Protected route: /dashboard (requires JWT token)
 *  - Redirects / → /dashboard or /login based on auth status
 */

import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import AuthProvider from "./context/AuthProvider";
import useAuth from "./hooks/useAuth";
import Navbar from "./components/Navbar";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";

/**
 * ProtectedRoute
 * Renders children only when the user is authenticated.
 * Otherwise, redirects to /login.
 */
const ProtectedRoute = ({ children }) => {
  const { loggedIn } = useAuth();
  return loggedIn ? children : <Navigate to="/login" replace />;
};

/**
 * AppRoutes
 * Separated from AuthProvider so hooks work inside the provider.
 */
const AppRoutes = () => {
  const { loggedIn } = useAuth();

  return (
    <>
      <Navbar />
      <main>
        <Routes>
          {/* Root redirect */}
          <Route
            path="/"
            element={<Navigate to={loggedIn ? "/dashboard" : "/login"} replace />}
          />

          {/* Public routes */}
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Protected route */}
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            }
          />

          {/* Catch-all */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </>
  );
};

/**
 * App
 * Wraps everything with BrowserRouter and AuthProvider.
 */
const App = () => {
  return (
    <BrowserRouter>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </BrowserRouter>
  );
};

export default App;
