import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { ThemeProvider, CssBaseline } from "@mui/material";
import { AuthProvider, useAuth } from "./context/AuthContext";
import theme from "./theme";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import AddListing from "./pages/AddListing";
import MatchNGO from "./pages/MatchNGO";
import ImpactDashboard from "./pages/ImpactDashboard";
import Predictions from "./pages/Predictions";

function PrivateRoute({ children }) {
  const { user } = useAuth();
  return user ? children : <Navigate to="/login" />;
}

export default function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <AuthProvider>
        <BrowserRouter>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/dashboard" element={<PrivateRoute><Dashboard /></PrivateRoute>} />
            <Route path="/add-listing" element={<PrivateRoute><AddListing /></PrivateRoute>} />
            <Route path="/match/:listingId" element={<PrivateRoute><MatchNGO /></PrivateRoute>} />
            <Route path="/impact" element={<PrivateRoute><ImpactDashboard /></PrivateRoute>} />
            <Route path="/predict" element={<PrivateRoute><Predictions /></PrivateRoute>} />
            <Route path="*" element={<Navigate to="/login" />} />
          </Routes>
        </BrowserRouter>
      </AuthProvider>
    </ThemeProvider>
  );
}
