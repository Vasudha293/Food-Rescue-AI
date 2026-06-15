import { useEffect, useState } from "react";
import {
  Box, Grid, Card, CardContent, Typography, Chip, Button,
  CircularProgress, TextField, InputAdornment, Skeleton,
} from "@mui/material";
import SearchIcon from "@mui/icons-material/Search";
import AddCircleOutlineIcon from "@mui/icons-material/AddCircleOutline";
import LocalDiningIcon from "@mui/icons-material/LocalDining";
import ScaleIcon from "@mui/icons-material/Scale";
import AccessTimeIcon from "@mui/icons-material/AccessTime";
import HandshakeOutlinedIcon from "@mui/icons-material/HandshakeOutlined";
import EcoIcon from "@mui/icons-material/NatureOutlined";
import { listingsAPI } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useNavigate } from "react-router-dom";
import Layout from "../components/Layout";

const RISK_CONFIG = {
  low: { color: "success", bg: "#dcfce7", text: "#15803d" },
  medium: { color: "warning", bg: "#fef3c7", text: "#92400e" },
  high: { color: "error", bg: "#fee2e2", text: "#991b1b" },
};

const CATEGORY_ICONS = {
  cooked_rice: "🍚", cooked_curry: "🍛", bread: "🍞", pastry: "🥐",
  raw_vegetables: "🥦", dairy: "🥛", cooked_meat: "🍖", salad: "🥗",
  soup: "🍲", dessert: "🍰", fruit: "🍎", sandwich: "🥪",
};

function ListingCard({ item, onMatch }) {
  const risk = item.risk_level || "low";
  const cfg = RISK_CONFIG[risk] || RISK_CONFIG.low;
  const icon = CATEGORY_ICONS[item.category] || "🍽️";

  return (
    <Card sx={{ height: "100%", display: "flex", flexDirection: "column" }}>
      <CardContent sx={{ flex: 1, p: 2.5 }}>
        {/* Header */}
        <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 1.5 }}>
          <Box sx={{
            width: 44, height: 44, borderRadius: "12px",
            bgcolor: "#f0fdf4", display: "flex", alignItems: "center",
            justifyContent: "center", fontSize: 22,
          }}>
            {icon}
          </Box>
          <Chip
            label={risk + " risk"}
            size="small"
            sx={{ bgcolor: cfg.bg, color: cfg.text, fontWeight: 600, fontSize: 11, height: 22 }}
          />
        </Box>

        <Typography variant="subtitle1" sx={{ fontWeight: 700, color: "#0f172a", mb: 0.3 }}>
          {item.food_name}
        </Typography>
        <Typography sx={{ fontSize: 13, color: "#64748b", mb: 1.5, textTransform: "capitalize" }}>
          {item.category?.replace(/_/g, " ")}
        </Typography>

        {item.description && (
          <Typography sx={{ fontSize: 13, color: "#475569", mb: 1.5, lineHeight: 1.5 }}>
            {item.description}
          </Typography>
        )}

        {/* Stats row */}
        <Box sx={{ display: "flex", gap: 2, mb: 2 }}>
          <Box sx={{ display: "flex", alignItems: "center", gap: 0.5 }}>
            <ScaleIcon sx={{ fontSize: 15, color: "#94a3b8" }} />
            <Typography sx={{ fontSize: 13, color: "#475569", fontWeight: 500 }}>{item.quantity_kg} kg</Typography>
          </Box>
          <Box sx={{ display: "flex", alignItems: "center", gap: 0.5 }}>
            <AccessTimeIcon sx={{ fontSize: 15, color: "#94a3b8" }} />
            <Typography sx={{ fontSize: 13, color: "#475569", fontWeight: 500 }}>{item.shelf_life_hours}h left</Typography>
          </Box>
        </Box>

        <Chip
          label={item.status}
          size="small"
          sx={{
            bgcolor: "#dcfce7", color: "#15803d", fontWeight: 600,
            fontSize: 11, height: 22, textTransform: "capitalize",
          }}
        />
      </CardContent>

      {onMatch && (
        <Box sx={{ px: 2.5, pb: 2.5 }}>
          <Button
            variant="contained"
            color="primary"
            fullWidth
            size="small"
            startIcon={<HandshakeOutlinedIcon />}
            onClick={() => onMatch(item.id)}
            sx={{ py: 1 }}
          >
            Find NGO Match
          </Button>
        </Box>
      )}
    </Card>
  );
}

export default function Dashboard() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [listings, setListings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");

  useEffect(() => {
    listingsAPI.getAvailable()
      .then((res) => setListings(res.data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  const filtered = listings.filter((l) =>
    l.food_name?.toLowerCase().includes(search.toLowerCase()) ||
    l.category?.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <Layout>
      <Box sx={{ p: { xs: 2, sm: 3, md: 4 } }}>
        {/* Page header */}
        <Box sx={{ mb: 4 }}>
          <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", flexWrap: "wrap", gap: 2 }}>
            <Box>
              <Typography variant="h5" sx={{ color: "#0f172a", mb: 0.5 }}>
                Food Listings
              </Typography>
              <Typography sx={{ color: "#64748b", fontSize: 14 }}>
                {loading ? "Loading…" : `${listings.length} available listing${listings.length !== 1 ? "s" : ""}`}
              </Typography>
            </Box>
            {user?.role === "donor" && (
              <Button
                variant="contained"
                color="primary"
                startIcon={<AddCircleOutlineIcon />}
                onClick={() => navigate("/add-listing")}
              >
                Add Listing
              </Button>
            )}
          </Box>

          {/* Search */}
          <TextField
            placeholder="Search by food name or category…"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            sx={{ mt: 2.5, maxWidth: 400 }}
            size="small"
            InputProps={{
              startAdornment: (
                <InputAdornment position="start">
                  <SearchIcon sx={{ color: "#94a3b8", fontSize: 20 }} />
                </InputAdornment>
              ),
            }}
          />
        </Box>

        {/* Grid */}
        {loading ? (
          <Grid container spacing={2.5}>
            {[...Array(6)].map((_, i) => (
              <Grid item xs={12} sm={6} md={4} key={i}>
                <Skeleton variant="rounded" height={220} sx={{ borderRadius: 2 }} />
              </Grid>
            ))}
          </Grid>
        ) : filtered.length === 0 ? (
          <Box sx={{
            textAlign: "center", py: 10,
            display: "flex", flexDirection: "column", alignItems: "center", gap: 2,
          }}>
            <Box sx={{
              width: 72, height: 72, borderRadius: "20px",
              bgcolor: "#f0fdf4", display: "flex", alignItems: "center", justifyContent: "center",
            }}>
              <EcoIcon sx={{ fontSize: 36, color: "#22c55e" }} />
            </Box>
            <Typography variant="h6" sx={{ color: "#374151" }}>No listings found</Typography>
            <Typography sx={{ color: "#94a3b8", fontSize: 14 }}>
              {search ? "Try a different search term" : "No food listings available right now"}
            </Typography>
          </Box>
        ) : (
          <Grid container spacing={2.5}>
            {filtered.map((item) => (
              <Grid item xs={12} sm={6} md={4} key={item.id}>
                <ListingCard
                  item={item}
                  onMatch={user?.role === "ngo" ? (id) => navigate(`/match/${id}`) : null}
                />
              </Grid>
            ))}
          </Grid>
        )}
      </Box>
    </Layout>
  );
}
