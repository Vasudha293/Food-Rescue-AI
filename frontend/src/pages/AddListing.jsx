import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { listingsAPI } from "../services/api";
import {
  Box, Button, TextField, Typography, Alert, MenuItem,
  Select, InputLabel, FormControl, Grid, Divider, InputAdornment,
} from "@mui/material";
import RestaurantMenuIcon from "@mui/icons-material/RestaurantMenu";
import ScaleIcon from "@mui/icons-material/Scale";
import ThermostatIcon from "@mui/icons-material/Thermostat";
import WaterDropOutlinedIcon from "@mui/icons-material/WaterDropOutlined";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import Layout from "../components/Layout";

const CATEGORIES = [
  "cooked_rice", "cooked_curry", "bread", "pastry", "raw_vegetables",
  "dairy", "cooked_meat", "salad", "soup", "dessert", "fruit", "sandwich",
];

const CATEGORY_EMOJIS = {
  cooked_rice: "🍚", cooked_curry: "🍛", bread: "🍞", pastry: "🥐",
  raw_vegetables: "🥦", dairy: "🥛", cooked_meat: "🍖", salad: "🥗",
  soup: "🍲", dessert: "🍰", fruit: "🍎", sandwich: "🥪",
};

export default function AddListing() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    food_name: "", category: "cooked_curry", quantity_kg: "",
    prepared_at: "", description: "", temp_c: 25, humidity: 60,
  });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      await listingsAPI.create({ ...form, quantity_kg: parseFloat(form.quantity_kg) });
      navigate("/dashboard");
    } catch (err) {
      setError(err.response?.data?.detail || "Failed to create listing");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Layout>
      <Box sx={{ p: { xs: 2, sm: 3, md: 4 }, maxWidth: 680, mx: "auto" }}>
        {/* Header */}
        <Box sx={{ mb: 3 }}>
          <Button
            startIcon={<ArrowBackIcon />}
            onClick={() => navigate("/dashboard")}
            sx={{ color: "#64748b", mb: 1.5, pl: 0, "&:hover": { bgcolor: "transparent", color: "#0f172a" } }}
          >
            Back to Dashboard
          </Button>
          <Typography variant="h5" sx={{ color: "#0f172a" }}>Add Food Listing</Typography>
          <Typography sx={{ color: "#64748b", fontSize: 14, mt: 0.5 }}>
            List surplus food so NGOs can find and collect it
          </Typography>
        </Box>

        {error && <Alert severity="error" sx={{ mb: 3 }}>{error}</Alert>}

        <Box sx={{
          bgcolor: "#fff", borderRadius: 3,
          border: "1px solid #e2e8f0",
          boxShadow: "0 1px 3px rgba(0,0,0,0.06)",
          overflow: "hidden",
        }}>
          <form onSubmit={handleSubmit}>
            {/* Section: Food Details */}
            <Box sx={{ p: 3 }}>
              <Box sx={{ display: "flex", alignItems: "center", gap: 1, mb: 2.5 }}>
                <Box sx={{
                  width: 32, height: 32, borderRadius: "8px",
                  bgcolor: "#f0fdf4", display: "flex", alignItems: "center", justifyContent: "center",
                }}>
                  <RestaurantMenuIcon sx={{ fontSize: 18, color: "#16a34a" }} />
                </Box>
                <Typography sx={{ fontWeight: 600, color: "#0f172a" }}>Food Details</Typography>
              </Box>

              <Grid container spacing={2}>
                <Grid item xs={12} sm={7}>
                  <TextField
                    label="Food Name" name="food_name" fullWidth value={form.food_name}
                    onChange={handleChange} required placeholder="e.g. Chicken Biryani"
                  />
                </Grid>
                <Grid item xs={12} sm={5}>
                  <FormControl fullWidth required>
                    <InputLabel>Category</InputLabel>
                    <Select name="category" value={form.category} label="Category" onChange={handleChange}>
                      {CATEGORIES.map((c) => (
                        <MenuItem key={c} value={c}>
                          {CATEGORY_EMOJIS[c]} {c.replace(/_/g, " ")}
                        </MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                </Grid>
                <Grid item xs={12} sm={6}>
                  <TextField
                    label="Quantity" name="quantity_kg" fullWidth value={form.quantity_kg}
                    onChange={handleChange} required type="number"
                    InputProps={{
                      endAdornment: <InputAdornment position="end">
                        <ScaleIcon sx={{ fontSize: 18, color: "#94a3b8" }} /> kg
                      </InputAdornment>,
                    }}
                  />
                </Grid>
                <Grid item xs={12} sm={6}>
                  <TextField
                    label="Prepared At" name="prepared_at" fullWidth value={form.prepared_at}
                    onChange={handleChange} required type="datetime-local"
                    InputLabelProps={{ shrink: true }}
                  />
                </Grid>
                <Grid item xs={12}>
                  <TextField
                    label="Description" name="description" fullWidth value={form.description}
                    onChange={handleChange} multiline rows={3}
                    placeholder="Any additional details about the food, packaging, allergens…"
                  />
                </Grid>
              </Grid>
            </Box>

            <Divider />

            {/* Section: Storage Conditions */}
            <Box sx={{ p: 3 }}>
              <Box sx={{ display: "flex", alignItems: "center", gap: 1, mb: 2.5 }}>
                <Box sx={{
                  width: 32, height: 32, borderRadius: "8px",
                  bgcolor: "#eff6ff", display: "flex", alignItems: "center", justifyContent: "center",
                }}>
                  <ThermostatIcon sx={{ fontSize: 18, color: "#0ea5e9" }} />
                </Box>
                <Typography sx={{ fontWeight: 600, color: "#0f172a" }}>Storage Conditions</Typography>
                <Typography sx={{ fontSize: 12, color: "#94a3b8", ml: 0.5 }}>(helps estimate shelf life)</Typography>
              </Box>

              <Grid container spacing={2}>
                <Grid item xs={12} sm={6}>
                  <TextField
                    label="Storage Temperature" name="temp_c" fullWidth value={form.temp_c}
                    onChange={handleChange} type="number"
                    InputProps={{
                      startAdornment: <InputAdornment position="start"><ThermostatIcon sx={{ fontSize: 18, color: "#94a3b8" }} /></InputAdornment>,
                      endAdornment: <InputAdornment position="end">°C</InputAdornment>,
                    }}
                  />
                </Grid>
                <Grid item xs={12} sm={6}>
                  <TextField
                    label="Humidity" name="humidity" fullWidth value={form.humidity}
                    onChange={handleChange} type="number"
                    InputProps={{
                      startAdornment: <InputAdornment position="start"><WaterDropOutlinedIcon sx={{ fontSize: 18, color: "#94a3b8" }} /></InputAdornment>,
                      endAdornment: <InputAdornment position="end">%</InputAdornment>,
                    }}
                  />
                </Grid>
              </Grid>
            </Box>

            <Divider />

            {/* Actions */}
            <Box sx={{ p: 3, display: "flex", gap: 2, justifyContent: "flex-end" }}>
              <Button variant="outlined" onClick={() => navigate("/dashboard")} sx={{ color: "#64748b", borderColor: "#e2e8f0" }}>
                Cancel
              </Button>
              <Button type="submit" variant="contained" color="primary" disabled={loading} sx={{ minWidth: 140 }}>
                {loading ? "Submitting…" : "Submit Listing"}
              </Button>
            </Box>
          </form>
        </Box>
      </Box>
    </Layout>
  );
}
