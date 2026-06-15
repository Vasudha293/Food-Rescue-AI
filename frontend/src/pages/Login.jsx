import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import {
  Box, Button, TextField, Typography, Paper, Alert, InputAdornment, IconButton,
} from "@mui/material";
import EmailOutlinedIcon from "@mui/icons-material/EmailOutlined";
import LockOutlinedIcon from "@mui/icons-material/LockOutlined";
import VisibilityOutlinedIcon from "@mui/icons-material/VisibilityOutlined";
import VisibilityOffOutlinedIcon from "@mui/icons-material/VisibilityOffOutlined";
import EcoIcon from "@mui/icons-material/NatureOutlined";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPass, setShowPass] = useState(false);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      const role = await login(email, password);
      navigate(role === "admin" ? "/admin" : "/dashboard");
    } catch {
      setError("Invalid email or password. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box
      sx={{
        minHeight: "100vh",
        display: "flex",
        background: "linear-gradient(135deg, #0f172a 0%, #1e3a2f 50%, #0f172a 100%)",
        position: "relative",
        overflow: "hidden",
      }}
    >
      {/* Decorative blobs */}
      <Box sx={{
        position: "absolute", top: -100, left: -100,
        width: 400, height: 400, borderRadius: "50%",
        background: "radial-gradient(circle, rgba(34,197,94,0.15) 0%, transparent 70%)",
        pointerEvents: "none",
      }} />
      <Box sx={{
        position: "absolute", bottom: -80, right: -80,
        width: 350, height: 350, borderRadius: "50%",
        background: "radial-gradient(circle, rgba(14,165,233,0.12) 0%, transparent 70%)",
        pointerEvents: "none",
      }} />

      {/* Left panel */}
      <Box sx={{
        display: { xs: "none", md: "flex" },
        flex: 1, flexDirection: "column", justifyContent: "center",
        alignItems: "center", p: 6, gap: 3,
      }}>
        <Box sx={{
          width: 80, height: 80, borderRadius: "20px",
          background: "linear-gradient(135deg, #16a34a, #22c55e)",
          display: "flex", alignItems: "center", justifyContent: "center",
          boxShadow: "0 8px 32px rgba(34,197,94,0.4)",
        }}>
          <EcoIcon sx={{ color: "#fff", fontSize: 44 }} />
        </Box>
        <Typography variant="h3" sx={{ color: "#fff", fontWeight: 800, textAlign: "center", lineHeight: 1.2 }}>
          Food Rescue<br />
          <Box component="span" sx={{ color: "#22c55e" }}>AI Platform</Box>
        </Typography>
        <Typography sx={{ color: "#94a3b8", textAlign: "center", maxWidth: 340, fontSize: 16, lineHeight: 1.7 }}>
          Connecting surplus food with communities in need — powered by intelligent matching and predictive analytics.
        </Typography>
        <Box sx={{ display: "flex", gap: 3, mt: 2 }}>
          {[["10K+", "Meals Saved"], ["500+", "NGO Partners"], ["98%", "Match Rate"]].map(([val, lbl]) => (
            <Box key={lbl} sx={{ textAlign: "center" }}>
              <Typography sx={{ color: "#22c55e", fontWeight: 800, fontSize: 22 }}>{val}</Typography>
              <Typography sx={{ color: "#64748b", fontSize: 12 }}>{lbl}</Typography>
            </Box>
          ))}
        </Box>
      </Box>

      {/* Right panel */}
      <Box sx={{
        display: "flex", alignItems: "center", justifyContent: "center",
        flex: { xs: 1, md: "0 0 460px" }, p: 3,
      }}>
        <Paper elevation={0} sx={{
          p: { xs: 3, sm: 5 }, width: "100%", maxWidth: 420,
          bgcolor: "rgba(255,255,255,0.97)",
          backdropFilter: "blur(20px)",
          border: "1px solid rgba(255,255,255,0.2)",
        }}>
          {/* Mobile logo */}
          <Box sx={{ display: { md: "none" }, mb: 3, textAlign: "center" }}>
            <Box sx={{
              width: 52, height: 52, borderRadius: "14px",
              background: "linear-gradient(135deg, #16a34a, #22c55e)",
              display: "inline-flex", alignItems: "center", justifyContent: "center",
              boxShadow: "0 4px 16px rgba(34,197,94,0.35)",
            }}>
              <EcoIcon sx={{ color: "#fff", fontSize: 28 }} />
            </Box>
          </Box>

          <Typography variant="h5" sx={{ fontWeight: 800, color: "#0f172a", mb: 0.5 }}>Welcome back</Typography>
          <Typography sx={{ color: "#64748b", mb: 3, fontSize: 14 }}>Sign in to your account to continue</Typography>

          {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

          <form onSubmit={handleSubmit}>
            <TextField
              label="Email address"
              fullWidth
              margin="normal"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              type="email"
              InputProps={{
                startAdornment: (
                  <InputAdornment position="start">
                    <EmailOutlinedIcon sx={{ color: "#94a3b8", fontSize: 20 }} />
                  </InputAdornment>
                ),
              }}
            />
            <TextField
              label="Password"
              fullWidth
              margin="normal"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              type={showPass ? "text" : "password"}
              InputProps={{
                startAdornment: (
                  <InputAdornment position="start">
                    <LockOutlinedIcon sx={{ color: "#94a3b8", fontSize: 20 }} />
                  </InputAdornment>
                ),
                endAdornment: (
                  <InputAdornment position="end">
                    <IconButton size="small" onClick={() => setShowPass(!showPass)} edge="end">
                      {showPass
                        ? <VisibilityOffOutlinedIcon sx={{ fontSize: 20 }} />
                        : <VisibilityOutlinedIcon sx={{ fontSize: 20 }} />}
                    </IconButton>
                  </InputAdornment>
                ),
              }}
            />
            <Button
              type="submit"
              variant="contained"
              color="primary"
              fullWidth
              disabled={loading}
              sx={{ mt: 2.5, py: 1.4, fontSize: 15 }}
            >
              {loading ? "Signing in…" : "Sign In"}
            </Button>
          </form>

          <Typography mt={3} variant="body2" sx={{ color: "#64748b", textAlign: "center" }}>
            Don't have an account?{" "}
            <Link to="/register" style={{ color: "#16a34a", fontWeight: 600, textDecoration: "none" }}>
              Create one
            </Link>
          </Typography>
        </Paper>
      </Box>
    </Box>
  );
}
