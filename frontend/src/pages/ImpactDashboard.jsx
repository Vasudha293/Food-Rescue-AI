import { useEffect, useState } from "react";
import {
  Box, Typography, Grid, Card, CardContent, CircularProgress, Divider,
} from "@mui/material";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell, Legend, CartesianGrid,
} from "recharts";
import { impactAPI, reportsAPI } from "../services/api";
import Layout from "../components/Layout";
import VolunteerActivismIcon from "@mui/icons-material/VolunteerActivism";
import LocalShippingOutlinedIcon from "@mui/icons-material/LocalShippingOutlined";
import ScaleIcon from "@mui/icons-material/Scale";
import RestaurantIcon from "@mui/icons-material/Restaurant";
import Co2Icon from "@mui/icons-material/Co2";

const COLORS = ["#16a34a", "#0ea5e9", "#8b5cf6", "#f59e0b", "#ef4444"];

const STAT_CONFIG = [
  { key: "total_donations", label: "Total Donations", icon: <VolunteerActivismIcon />, color: "#0ea5e9", bg: "#eff6ff" },
  { key: "delivered_donations", label: "Delivered", icon: <LocalShippingOutlinedIcon />, color: "#8b5cf6", bg: "#f5f3ff" },
  { key: "total_food_rescued_kg", label: "Food Rescued", icon: <ScaleIcon />, color: "#16a34a", bg: "#f0fdf4", suffix: " kg" },
  { key: "estimated_meals_saved", label: "Meals Saved", icon: <RestaurantIcon />, color: "#f59e0b", bg: "#fffbeb" },
  { key: "estimated_co2_saved_kg", label: "CO₂ Saved", icon: <Co2Icon />, color: "#ef4444", bg: "#fef2f2", suffix: " kg" },
];

function StatCard({ config, value }) {
  return (
    <Card sx={{ height: "100%" }}>
      <CardContent sx={{ p: 2.5 }}>
        <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
          <Box>
            <Typography sx={{ fontSize: 13, color: "#64748b", mb: 0.5 }}>{config.label}</Typography>
            <Typography variant="h5" sx={{ fontWeight: 800, color: "#0f172a" }}>
              {value?.toLocaleString()}{config.suffix || ""}
            </Typography>
          </Box>
          <Box sx={{
            width: 44, height: 44, borderRadius: "12px",
            bgcolor: config.bg, display: "flex", alignItems: "center", justifyContent: "center",
            color: config.color,
          }}>
            {config.icon}
          </Box>
        </Box>
      </CardContent>
    </Card>
  );
}

const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload?.length) {
    return (
      <Box sx={{ bgcolor: "#fff", border: "1px solid #e2e8f0", borderRadius: 2, p: 1.5, boxShadow: "0 4px 12px rgba(0,0,0,0.1)" }}>
        <Typography sx={{ fontSize: 12, color: "#64748b", mb: 0.5 }}>{label}</Typography>
        <Typography sx={{ fontSize: 14, fontWeight: 700, color: "#0f172a" }}>
          {payload[0].value?.toLocaleString()} {payload[0].name === "total_kg_donated" ? "kg" : ""}
        </Typography>
      </Box>
    );
  }
  return null;
};

export default function ImpactDashboard() {
  const [summary, setSummary] = useState(null);
  const [statusData, setStatusData] = useState([]);
  const [topDonors, setTopDonors] = useState([]);

  useEffect(() => {
    impactAPI.summary().then((r) => setSummary(r.data)).catch(console.error);
    reportsAPI.byStatus().then((r) => setStatusData(r.data)).catch(console.error);
    reportsAPI.topDonors().then((r) => setTopDonors(r.data)).catch(console.error);
  }, []);

  if (!summary) {
    return (
      <Layout>
        <Box sx={{ display: "flex", justifyContent: "center", alignItems: "center", height: "60vh" }}>
          <CircularProgress color="primary" />
        </Box>
      </Layout>
    );
  }

  return (
    <Layout>
      <Box sx={{ p: { xs: 2, sm: 3, md: 4 } }}>
        {/* Header */}
        <Box sx={{ mb: 4 }}>
          <Typography variant="h5" sx={{ color: "#0f172a" }}>Impact Dashboard</Typography>
          <Typography sx={{ color: "#64748b", fontSize: 14, mt: 0.5 }}>
            Real-time metrics on food rescued and communities served
          </Typography>
        </Box>

        {/* Stat cards */}
        <Grid container spacing={2.5} sx={{ mb: 4 }}>
          {STAT_CONFIG.map((cfg) => (
            <Grid item xs={6} sm={4} md={12 / 5} key={cfg.key}>
              <StatCard config={cfg} value={summary[cfg.key]} />
            </Grid>
          ))}
        </Grid>

        {/* Charts */}
        <Grid container spacing={3}>
          {/* Pie chart */}
          <Grid item xs={12} md={5}>
            <Card>
              <CardContent sx={{ p: 3 }}>
                <Typography variant="h6" sx={{ color: "#0f172a", mb: 0.5 }}>Donations by Status</Typography>
                <Typography sx={{ fontSize: 13, color: "#64748b", mb: 2 }}>Distribution across all donation states</Typography>
                <ResponsiveContainer width="100%" height={260}>
                  <PieChart>
                    <Pie
                      data={statusData}
                      dataKey="count"
                      nameKey="status"
                      cx="50%"
                      cy="50%"
                      outerRadius={90}
                      innerRadius={50}
                      paddingAngle={3}
                    >
                      {statusData.map((_, i) => (
                        <Cell key={i} fill={COLORS[i % COLORS.length]} />
                      ))}
                    </Pie>
                    <Legend
                      formatter={(value) => (
                        <span style={{ fontSize: 12, color: "#475569", textTransform: "capitalize" }}>{value}</span>
                      )}
                    />
                    <Tooltip
                      contentStyle={{ borderRadius: 10, border: "1px solid #e2e8f0", fontSize: 13 }}
                    />
                  </PieChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>
          </Grid>

          {/* Bar chart */}
          <Grid item xs={12} md={7}>
            <Card>
              <CardContent sx={{ p: 3 }}>
                <Typography variant="h6" sx={{ color: "#0f172a", mb: 0.5 }}>Top Donors</Typography>
                <Typography sx={{ fontSize: 13, color: "#64748b", mb: 2 }}>Organizations by total food donated (kg)</Typography>
                <ResponsiveContainer width="100%" height={260}>
                  <BarChart data={topDonors} barSize={28}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" vertical={false} />
                    <XAxis
                      dataKey="organization"
                      tick={{ fontSize: 11, fill: "#94a3b8" }}
                      axisLine={false}
                      tickLine={false}
                    />
                    <YAxis
                      tick={{ fontSize: 11, fill: "#94a3b8" }}
                      axisLine={false}
                      tickLine={false}
                    />
                    <Tooltip content={<CustomTooltip />} cursor={{ fill: "#f8fafc" }} />
                    <Bar
                      dataKey="total_kg_donated"
                      fill="url(#barGradient)"
                      radius={[6, 6, 0, 0]}
                    />
                    <defs>
                      <linearGradient id="barGradient" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#22c55e" />
                        <stop offset="100%" stopColor="#16a34a" />
                      </linearGradient>
                    </defs>
                  </BarChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </Box>
    </Layout>
  );
}
