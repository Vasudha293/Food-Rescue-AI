import { useState } from "react";
import {
  Box, Typography, TextField, Button, Alert, Grid,
  MenuItem, Select, InputLabel, FormControl, Divider, Chip,
} from "@mui/material";
import {
  LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer,
  CartesianGrid, Area, AreaChart,
} from "recharts";
import { predictAPI } from "../services/api";
import Layout from "../components/Layout";
import PsychologyIcon from "@mui/icons-material/Psychology";
import ThermostatIcon from "@mui/icons-material/Thermostat";
import TimelineIcon from "@mui/icons-material/Timeline";
import ScaleIcon from "@mui/icons-material/Scale";

const CATEGORIES = [
  "cooked_rice", "cooked_curry", "bread", "pastry", "raw_vegetables",
  "dairy", "cooked_meat", "salad", "soup", "dessert", "fruit", "sandwich",
];

function SectionCard({ icon, title, subtitle, color = "#16a34a", bg = "#f0fdf4", children }) {
  return (
    <Box sx={{
      bgcolor: "#fff", borderRadius: 3,
      border: "1px solid #e2e8f0",
      boxShadow: "0 1px 3px rgba(0,0,0,0.06)",
      overflow: "hidden", height: "100%",
    }}>
      <Box sx={{ p: 2.5, borderBottom: "1px solid #f1f5f9" }}>
        <Box sx={{ display: "flex", alignItems: "center", gap: 1.5 }}>
          <Box sx={{
            width: 36, height: 36, borderRadius: "10px",
            bgcolor: bg, display: "flex", alignItems: "center", justifyContent: "center",
            color: color,
          }}>
            {icon}
          </Box>
          <Box>
            <Typography sx={{ fontWeight: 700, color: "#0f172a", fontSize: 15 }}>{title}</Typography>
            {subtitle && <Typography sx={{ fontSize: 12, color: "#94a3b8" }}>{subtitle}</Typography>}
          </Box>
        </Box>
      </Box>
      <Box sx={{ p: 2.5 }}>{children}</Box>
    </Box>
  );
}

const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload?.length) {
    return (
      <Box sx={{ bgcolor: "#fff", border: "1px solid #e2e8f0", borderRadius: 2, p: 1.5, boxShadow: "0 4px 12px rgba(0,0,0,0.1)" }}>
        <Typography sx={{ fontSize: 12, color: "#64748b", mb: 0.3 }}>{label}</Typography>
        <Typography sx={{ fontSize: 14, fontWeight: 700, color: "#16a34a" }}>
          {payload[0].value?.toFixed(1)} kg
        </Typography>
      </Box>
    );
  }
  return null;
};

export default function Predictions() {
  const [surplusForm, setSurplusForm] = useState({
    day_of_week: 1, month: 6, is_weekend: 0, is_holiday: 0,
    org_type: "restaurant", avg_covers: 100, event_size: 0,
  });
  const [surplusResult, setSurplusResult] = useState(null);
  const [surplusLoading, setSurplusLoading] = useState(false);

  const [shelfForm, setShelfForm] = useState({
    category: "cooked_curry", temp_c: 25, humidity: 60, hours_since_prep: 2,
  });
  const [shelfResult, setShelfResult] = useState(null);
  const [shelfLoading, setShelfLoading] = useState(false);

  const [forecastData, setForecastData] = useState([]);
  const [donorId, setDonorId] = useState(1);
  const [forecastLoading, setForecastLoading] = useState(false);

  const predictSurplus = async () => {
    setSurplusLoading(true);
    try {
      const res = await predictAPI.surplus(surplusForm);
      setSurplusResult(res.data.predicted_surplus_kg);
    } catch { /* ignore */ }
    finally { setSurplusLoading(false); }
  };

  const predictShelf = async () => {
    setShelfLoading(true);
    try {
      const res = await predictAPI.shelfLife(shelfForm);
      setShelfResult(res.data);
    } catch { /* ignore */ }
    finally { setShelfLoading(false); }
  };

  const getForecast = async () => {
    setForecastLoading(true);
    try {
      const res = await predictAPI.forecast(donorId);
      setForecastData(res.data);
    } catch { /* ignore */ }
    finally { setForecastLoading(false); }
  };

  const riskSeverity = shelfResult?.risk_level === "high" ? "error"
    : shelfResult?.risk_level === "medium" ? "warning" : "success";

  return (
    <Layout>
      <Box sx={{ p: { xs: 2, sm: 3, md: 4 } }}>
        {/* Header */}
        <Box sx={{ mb: 4 }}>
          <Typography variant="h5" sx={{ color: "#0f172a" }}>ML Predictions</Typography>
          <Typography sx={{ color: "#64748b", fontSize: 14, mt: 0.5 }}>
            AI-powered forecasting to reduce waste and optimize donations
          </Typography>
        </Box>

        <Grid container spacing={3}>
          {/* Surplus Predictor */}
          <Grid item xs={12} md={4}>
            <SectionCard
              icon={<ScaleIcon />}
              title="Surplus Predictor"
              subtitle="Estimate food surplus quantity"
              color="#16a34a"
              bg="#f0fdf4"
            >
              <Grid container spacing={1.5}>
                <Grid item xs={6}>
                  <TextField
                    label="Day of Week" size="small" fullWidth type="number"
                    helperText="0 = Monday"
                    value={surplusForm.day_of_week}
                    onChange={(e) => setSurplusForm({ ...surplusForm, day_of_week: +e.target.value })}
                  />
                </Grid>
                <Grid item xs={6}>
                  <TextField
                    label="Month" size="small" fullWidth type="number"
                    value={surplusForm.month}
                    onChange={(e) => setSurplusForm({ ...surplusForm, month: +e.target.value })}
                  />
                </Grid>
                <Grid item xs={12}>
                  <TextField
                    label="Avg Covers / Guests" size="small" fullWidth type="number"
                    value={surplusForm.avg_covers}
                    onChange={(e) => setSurplusForm({ ...surplusForm, avg_covers: +e.target.value })}
                  />
                </Grid>
                <Grid item xs={12}>
                  <FormControl fullWidth size="small">
                    <InputLabel>Org Type</InputLabel>
                    <Select
                      value={surplusForm.org_type}
                      label="Org Type"
                      onChange={(e) => setSurplusForm({ ...surplusForm, org_type: e.target.value })}
                    >
                      {["restaurant", "hotel", "bakery", "catering", "supermarket"].map((t) => (
                        <MenuItem key={t} value={t} sx={{ textTransform: "capitalize" }}>{t}</MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                </Grid>
              </Grid>
              <Button
                variant="contained" color="primary" fullWidth
                sx={{ mt: 2 }} onClick={predictSurplus} disabled={surplusLoading}
                startIcon={<PsychologyIcon />}
              >
                {surplusLoading ? "Predicting…" : "Predict Surplus"}
              </Button>
              {surplusResult !== null && (
                <Box sx={{
                  mt: 2, p: 2, bgcolor: "#f0fdf4", borderRadius: 2,
                  border: "1px solid #bbf7d0", textAlign: "center",
                }}>
                  <Typography sx={{ fontSize: 12, color: "#64748b" }}>Predicted Surplus</Typography>
                  <Typography variant="h4" sx={{ fontWeight: 800, color: "#16a34a" }}>
                    {surplusResult} <Box component="span" sx={{ fontSize: 18 }}>kg</Box>
                  </Typography>
                </Box>
              )}
            </SectionCard>
          </Grid>

          {/* Shelf Life Estimator */}
          <Grid item xs={12} md={4}>
            <SectionCard
              icon={<ThermostatIcon />}
              title="Shelf-Life Estimator"
              subtitle="Check food safety window"
              color="#0ea5e9"
              bg="#eff6ff"
            >
              <Grid container spacing={1.5}>
                <Grid item xs={12}>
                  <FormControl fullWidth size="small">
                    <InputLabel>Food Category</InputLabel>
                    <Select
                      value={shelfForm.category}
                      label="Food Category"
                      onChange={(e) => setShelfForm({ ...shelfForm, category: e.target.value })}
                    >
                      {CATEGORIES.map((c) => (
                        <MenuItem key={c} value={c} sx={{ textTransform: "capitalize" }}>
                          {c.replace(/_/g, " ")}
                        </MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                </Grid>
                <Grid item xs={6}>
                  <TextField
                    label="Temp (°C)" size="small" fullWidth type="number"
                    value={shelfForm.temp_c}
                    onChange={(e) => setShelfForm({ ...shelfForm, temp_c: +e.target.value })}
                  />
                </Grid>
                <Grid item xs={6}>
                  <TextField
                    label="Humidity (%)" size="small" fullWidth type="number"
                    value={shelfForm.humidity}
                    onChange={(e) => setShelfForm({ ...shelfForm, humidity: +e.target.value })}
                  />
                </Grid>
                <Grid item xs={12}>
                  <TextField
                    label="Hours Since Prep" size="small" fullWidth type="number"
                    value={shelfForm.hours_since_prep}
                    onChange={(e) => setShelfForm({ ...shelfForm, hours_since_prep: +e.target.value })}
                  />
                </Grid>
              </Grid>
              <Button
                variant="contained"
                sx={{
                  mt: 2, background: "linear-gradient(135deg, #0284c7, #0ea5e9)",
                  "&:hover": { boxShadow: "0 4px 12px rgba(14,165,233,0.35)" },
                }}
                fullWidth onClick={predictShelf} disabled={shelfLoading}
                startIcon={<ThermostatIcon />}
              >
                {shelfLoading ? "Estimating…" : "Estimate Shelf Life"}
              </Button>
              {shelfResult && (
                <Alert severity={riskSeverity} sx={{ mt: 2 }}>
                  <Typography sx={{ fontWeight: 700, fontSize: 15 }}>
                    {shelfResult.remaining_hours}h remaining
                  </Typography>
                  <Typography sx={{ fontSize: 13 }}>
                    Risk level: <strong style={{ textTransform: "capitalize" }}>{shelfResult.risk_level}</strong>
                  </Typography>
                </Alert>
              )}
            </SectionCard>
          </Grid>

          {/* Demand Forecast */}
          <Grid item xs={12} md={4}>
            <SectionCard
              icon={<TimelineIcon />}
              title="7-Day Forecast"
              subtitle="Surplus prediction over next week"
              color="#8b5cf6"
              bg="#f5f3ff"
            >
              <TextField
                label="Donor ID" size="small" fullWidth type="number"
                value={donorId}
                onChange={(e) => setDonorId(+e.target.value)}
                sx={{ mb: 2 }}
              />
              <Button
                variant="contained"
                sx={{
                  background: "linear-gradient(135deg, #7c3aed, #8b5cf6)",
                  "&:hover": { boxShadow: "0 4px 12px rgba(139,92,246,0.35)" },
                }}
                fullWidth onClick={getForecast} disabled={forecastLoading}
                startIcon={<TimelineIcon />}
              >
                {forecastLoading ? "Forecasting…" : "Generate Forecast"}
              </Button>
              {forecastData.length > 0 && (
                <Box sx={{ mt: 2 }}>
                  <Typography sx={{ fontSize: 12, color: "#64748b", mb: 1 }}>
                    {forecastData.length} days forecasted
                  </Typography>
                  <Box sx={{ display: "flex", gap: 1, flexWrap: "wrap" }}>
                    {forecastData.slice(0, 3).map((d) => (
                      <Chip
                        key={d.date}
                        label={`${d.date}: ${d.predicted_surplus_kg?.toFixed(1)}kg`}
                        size="small"
                        sx={{ bgcolor: "#f5f3ff", color: "#7c3aed", fontWeight: 500, fontSize: 11 }}
                      />
                    ))}
                  </Box>
                </Box>
              )}
            </SectionCard>
          </Grid>

          {/* Forecast Chart */}
          {forecastData.length > 0 && (
            <Grid item xs={12}>
              <Box sx={{
                bgcolor: "#fff", borderRadius: 3,
                border: "1px solid #e2e8f0",
                boxShadow: "0 1px 3px rgba(0,0,0,0.06)",
                p: 3,
              }}>
                <Typography variant="h6" sx={{ color: "#0f172a", mb: 0.5 }}>Surplus Forecast Chart</Typography>
                <Typography sx={{ fontSize: 13, color: "#64748b", mb: 3 }}>
                  Predicted daily surplus over the next 7 days
                </Typography>
                <ResponsiveContainer width="100%" height={280}>
                  <AreaChart data={forecastData}>
                    <defs>
                      <linearGradient id="forecastGradient" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#22c55e" stopOpacity={0.15} />
                        <stop offset="95%" stopColor="#22c55e" stopOpacity={0} />
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" vertical={false} />
                    <XAxis
                      dataKey="date"
                      tick={{ fontSize: 12, fill: "#94a3b8" }}
                      axisLine={false}
                      tickLine={false}
                    />
                    <YAxis
                      tick={{ fontSize: 12, fill: "#94a3b8" }}
                      axisLine={false}
                      tickLine={false}
                    />
                    <Tooltip content={<CustomTooltip />} />
                    <Area
                      type="monotone"
                      dataKey="predicted_surplus_kg"
                      stroke="#16a34a"
                      strokeWidth={2.5}
                      fill="url(#forecastGradient)"
                      dot={{ fill: "#16a34a", r: 4, strokeWidth: 0 }}
                      activeDot={{ r: 6, fill: "#16a34a" }}
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </Box>
            </Grid>
          )}
        </Grid>
      </Box>
    </Layout>
  );
}
