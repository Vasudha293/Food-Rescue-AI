import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { donationsAPI } from "../services/api";
import {
  Box, Typography, Card, CardContent, Button, Chip,
  CircularProgress, Alert, Grid, LinearProgress,
} from "@mui/material";
import LocationOnOutlinedIcon from "@mui/icons-material/LocationOnOutlined";
import PeopleOutlineIcon from "@mui/icons-material/PeopleOutline";
import ScaleIcon from "@mui/icons-material/Scale";
import StarOutlineIcon from "@mui/icons-material/StarOutline";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import HandshakeOutlinedIcon from "@mui/icons-material/HandshakeOutlined";
import Layout from "../components/Layout";

function NGOCard({ ngo, onDonate, donating }) {
  const score = Math.min(100, Math.round((ngo.priority_score || 0) * 10));

  return (
    <Card sx={{ height: "100%" }}>
      <CardContent sx={{ p: 3 }}>
        {/* Header */}
        <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 2 }}>
          <Box sx={{
            width: 48, height: 48, borderRadius: "14px",
            background: "linear-gradient(135deg, #8b5cf6, #a78bfa)",
            display: "flex", alignItems: "center", justifyContent: "center",
            fontSize: 22, flexShrink: 0,
          }}>
            🏠
          </Box>
          <Chip
            label={`${ngo.distance_km} km`}
            size="small"
            icon={<LocationOnOutlinedIcon sx={{ fontSize: "14px !important" }} />}
            sx={{ bgcolor: "#eff6ff", color: "#0284c7", fontWeight: 600, fontSize: 12 }}
          />
        </Box>

        <Typography variant="subtitle1" sx={{ fontWeight: 700, color: "#0f172a", mb: 0.5 }}>
          {ngo.name}
        </Typography>

        {/* Priority score bar */}
        <Box sx={{ mb: 2 }}>
          <Box sx={{ display: "flex", justifyContent: "space-between", mb: 0.5 }}>
            <Typography sx={{ fontSize: 12, color: "#64748b" }}>Priority Score</Typography>
            <Typography sx={{ fontSize: 12, fontWeight: 600, color: "#16a34a" }}>{ngo.priority_score}</Typography>
          </Box>
          <LinearProgress
            variant="determinate"
            value={score}
            sx={{
              height: 6, borderRadius: 3,
              bgcolor: "#f0fdf4",
              "& .MuiLinearProgress-bar": {
                background: "linear-gradient(90deg, #16a34a, #22c55e)",
                borderRadius: 3,
              },
            }}
          />
        </Box>

        {/* Stats */}
        <Grid container spacing={1} sx={{ mb: 2.5 }}>
          {[
            { icon: <ScaleIcon sx={{ fontSize: 15 }} />, label: "Capacity", value: `${ngo.capacity_kg} kg` },
            { icon: <PeopleOutlineIcon sx={{ fontSize: 15 }} />, label: "Beneficiaries", value: ngo.beneficiaries_count },
          ].map((stat) => (
            <Grid item xs={6} key={stat.label}>
              <Box sx={{ bgcolor: "#f8fafc", borderRadius: 2, p: 1.5, textAlign: "center" }}>
                <Box sx={{ color: "#94a3b8", display: "flex", justifyContent: "center", mb: 0.3 }}>{stat.icon}</Box>
                <Typography sx={{ fontSize: 14, fontWeight: 700, color: "#0f172a" }}>{stat.value}</Typography>
                <Typography sx={{ fontSize: 11, color: "#94a3b8" }}>{stat.label}</Typography>
              </Box>
            </Grid>
          ))}
        </Grid>

        <Button
          variant="contained"
          color="primary"
          fullWidth
          startIcon={<HandshakeOutlinedIcon />}
          onClick={() => onDonate(ngo.id)}
          disabled={donating === ngo.id}
          sx={{ py: 1.1 }}
        >
          {donating === ngo.id ? "Scheduling…" : "Donate to this NGO"}
        </Button>
      </CardContent>
    </Card>
  );
}

export default function MatchNGO() {
  const { listingId } = useParams();
  const navigate = useNavigate();
  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [donating, setDonating] = useState(null);

  useEffect(() => {
    donationsAPI.getMatches(listingId)
      .then((res) => setMatches(res.data))
      .catch(() => setError("Failed to load matches. Please try again."))
      .finally(() => setLoading(false));
  }, [listingId]);

  const handleDonate = async (ngoId) => {
    setDonating(ngoId);
    setError("");
    try {
      await donationsAPI.create({
        listing_id: parseInt(listingId),
        ngo_id: ngoId,
        scheduled_pickup: new Date(Date.now() + 3600000).toISOString(),
      });
      setSuccess("Donation scheduled successfully! Redirecting…");
      setTimeout(() => navigate("/dashboard"), 2000);
    } catch {
      setError("Failed to create donation. Please try again.");
      setDonating(null);
    }
  };

  return (
    <Layout>
      <Box sx={{ p: { xs: 2, sm: 3, md: 4 } }}>
        {/* Header */}
        <Box sx={{ mb: 4 }}>
          <Button
            startIcon={<ArrowBackIcon />}
            onClick={() => navigate("/dashboard")}
            sx={{ color: "#64748b", mb: 1.5, pl: 0, "&:hover": { bgcolor: "transparent", color: "#0f172a" } }}
          >
            Back to Dashboard
          </Button>
          <Typography variant="h5" sx={{ color: "#0f172a" }}>NGO Matches</Typography>
          <Typography sx={{ color: "#64748b", fontSize: 14, mt: 0.5 }}>
            AI-ranked NGOs for Listing #{listingId} — sorted by proximity and need
          </Typography>
        </Box>

        {error && <Alert severity="error" sx={{ mb: 3 }}>{error}</Alert>}
        {success && <Alert severity="success" sx={{ mb: 3 }}>{success}</Alert>}

        {loading ? (
          <Box sx={{ display: "flex", justifyContent: "center", py: 8 }}>
            <CircularProgress color="primary" />
          </Box>
        ) : matches.length === 0 ? (
          <Box sx={{ textAlign: "center", py: 8 }}>
            <Typography variant="h6" sx={{ color: "#374151" }}>No matches found</Typography>
            <Typography sx={{ color: "#94a3b8", fontSize: 14, mt: 1 }}>
              No NGOs are currently available for this listing
            </Typography>
          </Box>
        ) : (
          <Grid container spacing={2.5}>
            {matches.map((ngo) => (
              <Grid item xs={12} sm={6} md={4} key={ngo.id}>
                <NGOCard ngo={ngo} onDonate={handleDonate} donating={donating} />
              </Grid>
            ))}
          </Grid>
        )}
      </Box>
    </Layout>
  );
}
