import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { authAPI } from "../services/api";
import {
  Box, Button, TextField, Typography, Paper, Alert,
  MenuItem, Select, InputLabel, FormControl, InputAdornment, Grid,
} from "@mui/material";
import PersonOutlineIcon from "@mui/icons-material/PersonOutline";
import EmailOutlinedIcon from "@mui/icons-material/EmailOutlined";
import LockOutlinedIcon from "@mui/icons-material/LockOutlined";
import PhoneOutlinedIcon from "@mui/icons-material/PhoneOutlined";
import BusinessOutlinedIcon from "@mui/icons-material/BusinessOutlined";
import EcoIcon from "@mui/icons-material/NatureOutlined";

const ROLE_INFO = {
  donor: { label: "Donor", desc: "Restaurant, hotel, bakery or any food business", color: "#0ea5e9" },
  ngo: { label: "NGO / Shelter", desc: "Non-profit organization serving communities", color: "#8b5cf6" },
  volunteer: { label: "Volunteer", desc: "Individual helping with food delivery", color: "#f59e0b" },
};

export default function Register() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    name: "", email: "", password: "", role: "donor", phone: "", organization_name: "",
  });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      await authAPI.register(form);
      navigate("/login");
    } catch (err) {
      const detail = err.response?.data?.detail;
      if (Array.isArray(detail)) {
        // Pydantic validation errors come as an array
        setError(detail.map((d) => d.msg).join(", "));
      } else {
        setError(detail || err.message || "Registration failed. Please try again.");
      }
    } finally {
      setLoading(false);
    }
  };

  const showOrgName = form.role === "donor" || form.role === "ngo";

  return (
    <Box sx={{
      minHeight: "100vh",
      display: "flex", alignItems: "center", justifyContent: "center",
      background: "linear-gradient(135deg, #0f172a 0%, #1e3a2f 50%, #0f172a 100%)",
      p: 3, position: "relative", overflow: "hidden",
    }}>
      <Box sx={{
        position: "absolute", top: -120, right: -120,
        width: 450, height: 450, borderRadius: "50%",
        background: "radial-gradient(circle, rgba(34,197,94,0.12) 0%, transparent 70%)",
        pointerEvents: "none",
      }} />

      <Paper elevation={0} sx={{
        p: { xs: 3, sm: 5 }, width: "100%", maxWidth: 520,
        bgcolor: "rgba(255,255,255,0.97)",
      }}>
        {/* Header */}
        <Box sx={{ display: "flex", alignItems: "center", gap: 1.5, mb: 3 }}>
          <Box sx={{
            width: 44, height: 44, borderRadius: "12px",
            background: "linear-gradient(135deg, #16a34a, #22c55e)",
            display: "flex", alignItems: "center", justifyContent: "center",
            boxShadow: "0 4px 12px rgba(34,197,94,0.35)",
          }}>
            <EcoIcon sx={{ color: "#fff", fontSize: 24 }} />
          </Box>
          <Box>
            <Typography variant="h5" sx={{ fontWeight: 800, color: "#0f172a", lineHeight: 1.2 }}>Create Account</Typography>
            <Typography sx={{ color: "#64748b", fontSize: 13 }}>Join the Food Rescue network</Typography>
          </Box>
        </Box>

        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

        <form onSubmit={handleSubmit}>
          <Grid container spacing={2}>
            <Grid item xs={12}>
              <TextField
                label="Full Name" name="name" fullWidth value={form.name} onChange={handleChange} required
                InputProps={{ startAdornment: <InputAdornment position="start"><PersonOutlineIcon sx={{ color: "#94a3b8", fontSize: 20 }} /></InputAdornment> }}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                label="Email" name="email" fullWidth value={form.email} onChange={handleChange} required type="email"
                InputProps={{ startAdornment: <InputAdornment position="start"><EmailOutlinedIcon sx={{ color: "#94a3b8", fontSize: 20 }} /></InputAdornment> }}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField
                label="Phone" name="phone" fullWidth value={form.phone} onChange={handleChange}
                InputProps={{ startAdornment: <InputAdornment position="start"><PhoneOutlinedIcon sx={{ color: "#94a3b8", fontSize: 20 }} /></InputAdornment> }}
              />
            </Grid>
            <Grid item xs={12}>
              <TextField
                label="Password" name="password" fullWidth value={form.password} onChange={handleChange} required type="password"
                InputProps={{ startAdornment: <InputAdornment position="start"><LockOutlinedIcon sx={{ color: "#94a3b8", fontSize: 20 }} /></InputAdornment> }}
              />
            </Grid>

            {/* Role selector */}
            <Grid item xs={12}>
              <Typography sx={{ fontSize: 13, fontWeight: 600, color: "#374151", mb: 1 }}>I am a…</Typography>
              <Box sx={{ display: "flex", gap: 1.5, flexWrap: "wrap" }}>
                {Object.entries(ROLE_INFO).map(([key, info]) => (
                  <Box
                    key={key}
                    onClick={() => setForm({ ...form, role: key })}
                    sx={{
                      flex: "1 1 120px", p: 1.5, borderRadius: 2, cursor: "pointer",
                      border: `2px solid ${form.role === key ? info.color : "#e2e8f0"}`,
                      bgcolor: form.role === key ? `${info.color}10` : "#fff",
                      transition: "all 0.15s",
                      "&:hover": { borderColor: info.color },
                    }}
                  >
                    <Typography sx={{ fontWeight: 600, fontSize: 13, color: form.role === key ? info.color : "#374151" }}>
                      {info.label}
                    </Typography>
                    <Typography sx={{ fontSize: 11, color: "#94a3b8", mt: 0.3 }}>{info.desc}</Typography>
                  </Box>
                ))}
              </Box>
            </Grid>

            {showOrgName && (
              <Grid item xs={12}>
                <TextField
                  label="Organization Name" name="organization_name" fullWidth value={form.organization_name} onChange={handleChange} required
                  InputProps={{ startAdornment: <InputAdornment position="start"><BusinessOutlinedIcon sx={{ color: "#94a3b8", fontSize: 20 }} /></InputAdornment> }}
                />
              </Grid>
            )}

            <Grid item xs={12}>
              <Button
                type="submit" variant="contained" color="primary" fullWidth
                disabled={loading} sx={{ py: 1.4, fontSize: 15, mt: 0.5 }}
              >
                {loading ? "Creating account…" : "Create Account"}
              </Button>
            </Grid>
          </Grid>
        </form>

        <Typography mt={2.5} variant="body2" sx={{ color: "#64748b", textAlign: "center" }}>
          Already have an account?{" "}
          <Link to="/login" style={{ color: "#16a34a", fontWeight: 600, textDecoration: "none" }}>Sign in</Link>
        </Typography>
      </Paper>
    </Box>
  );
}
