import { useState } from "react";
import {
  Box, Drawer, List, ListItem, ListItemButton, ListItemIcon, ListItemText,
  AppBar, Toolbar, Typography, IconButton, Avatar, Chip, Divider, Tooltip,
} from "@mui/material";
import DashboardIcon from "@mui/icons-material/Dashboard";
import AddCircleOutlineIcon from "@mui/icons-material/AddCircleOutline";
import BarChartIcon from "@mui/icons-material/BarChart";
import PsychologyIcon from "@mui/icons-material/Psychology";
import LogoutIcon from "@mui/icons-material/Logout";
import MenuIcon from "@mui/icons-material/Menu";
import EcoIcon from "@mui/icons-material/NatureOutlined";
import { useNavigate, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

const DRAWER_WIDTH = 240;

const navItems = [
  { label: "Dashboard", icon: <DashboardIcon />, path: "/dashboard", roles: ["donor", "ngo", "volunteer", "admin"] },
  { label: "Add Listing", icon: <AddCircleOutlineIcon />, path: "/add-listing", roles: ["donor"] },
  { label: "Impact", icon: <BarChartIcon />, path: "/impact", roles: ["donor", "ngo", "volunteer", "admin"] },
  { label: "Predictions", icon: <PsychologyIcon />, path: "/predict", roles: ["donor", "ngo", "admin"] },
];

export default function Layout({ children }) {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [mobileOpen, setMobileOpen] = useState(false);

  const roleColor = { donor: "#0ea5e9", ngo: "#8b5cf6", volunteer: "#f59e0b", admin: "#ef4444" };

  const drawerContent = (
    <Box sx={{ height: "100%", display: "flex", flexDirection: "column", bgcolor: "#0f172a" }}>
      {/* Logo */}
      <Box sx={{ p: 3, display: "flex", alignItems: "center", gap: 1.5 }}>
        <Box sx={{
          width: 38, height: 38, borderRadius: "10px",
          background: "linear-gradient(135deg, #16a34a, #22c55e)",
          display: "flex", alignItems: "center", justifyContent: "center",
        }}>
          <EcoIcon sx={{ color: "#fff", fontSize: 22 }} />
        </Box>
        <Box>
          <Typography sx={{ color: "#fff", fontWeight: 700, fontSize: 15, lineHeight: 1.2 }}>Food Rescue</Typography>
          <Typography sx={{ color: "#22c55e", fontWeight: 600, fontSize: 12 }}>AI Platform</Typography>
        </Box>
      </Box>

      <Divider sx={{ borderColor: "rgba(255,255,255,0.08)", mx: 2 }} />

      {/* User info */}
      <Box sx={{ px: 2, py: 2 }}>
        <Box sx={{
          display: "flex", alignItems: "center", gap: 1.5,
          bgcolor: "rgba(255,255,255,0.06)", borderRadius: 2, p: 1.5,
        }}>
          <Avatar sx={{
            width: 36, height: 36, fontSize: 14, fontWeight: 700,
            bgcolor: roleColor[user?.role] || "#16a34a",
          }}>
            {user?.name?.[0]?.toUpperCase() || "U"}
          </Avatar>
          <Box sx={{ overflow: "hidden" }}>
            <Typography sx={{ color: "#f1f5f9", fontWeight: 600, fontSize: 13, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>
              {user?.name || "User"}
            </Typography>
            <Chip
              label={user?.role}
              size="small"
              sx={{
                height: 18, fontSize: 10, fontWeight: 600,
                bgcolor: roleColor[user?.role] || "#16a34a",
                color: "#fff", "& .MuiChip-label": { px: 1 },
              }}
            />
          </Box>
        </Box>
      </Box>

      {/* Nav */}
      <List sx={{ px: 1.5, flex: 1 }}>
        {navItems
          .filter((item) => item.roles.includes(user?.role))
          .map((item) => {
            const active = location.pathname === item.path;
            return (
              <ListItem key={item.path} disablePadding sx={{ mb: 0.5 }}>
                <ListItemButton
                  onClick={() => { navigate(item.path); setMobileOpen(false); }}
                  sx={{
                    borderRadius: 2,
                    bgcolor: active ? "rgba(34,197,94,0.15)" : "transparent",
                    "&:hover": { bgcolor: "rgba(255,255,255,0.07)" },
                    py: 1,
                  }}
                >
                  <ListItemIcon sx={{ minWidth: 36, color: active ? "#22c55e" : "#94a3b8" }}>
                    {item.icon}
                  </ListItemIcon>
                  <ListItemText
                    primary={item.label}
                    primaryTypographyProps={{
                      fontSize: 14, fontWeight: active ? 600 : 400,
                      color: active ? "#f1f5f9" : "#94a3b8",
                    }}
                  />
                  {active && (
                    <Box sx={{ width: 3, height: 20, bgcolor: "#22c55e", borderRadius: 2 }} />
                  )}
                </ListItemButton>
              </ListItem>
            );
          })}
      </List>

      {/* Logout */}
      <Box sx={{ p: 2 }}>
        <Divider sx={{ borderColor: "rgba(255,255,255,0.08)", mb: 2 }} />
        <ListItemButton
          onClick={() => { logout(); navigate("/login"); }}
          sx={{ borderRadius: 2, "&:hover": { bgcolor: "rgba(239,68,68,0.12)" } }}
        >
          <ListItemIcon sx={{ minWidth: 36, color: "#f87171" }}>
            <LogoutIcon fontSize="small" />
          </ListItemIcon>
          <ListItemText primary="Logout" primaryTypographyProps={{ fontSize: 14, color: "#f87171", fontWeight: 500 }} />
        </ListItemButton>
      </Box>
    </Box>
  );

  return (
    <Box sx={{ display: "flex", minHeight: "100vh" }}>
      {/* Mobile AppBar */}
      <AppBar
        position="fixed"
        sx={{
          display: { md: "none" },
          bgcolor: "#0f172a",
          boxShadow: "0 1px 0 rgba(255,255,255,0.08)",
          zIndex: (theme) => theme.zIndex.drawer + 1,
        }}
      >
        <Toolbar>
          <IconButton color="inherit" edge="start" onClick={() => setMobileOpen(!mobileOpen)} sx={{ mr: 1 }}>
            <MenuIcon />
          </IconButton>
          <EcoIcon sx={{ color: "#22c55e", mr: 1 }} />
          <Typography variant="h6" sx={{ color: "#fff", fontWeight: 700 }}>Food Rescue AI</Typography>
        </Toolbar>
      </AppBar>

      {/* Sidebar */}
      <Box component="nav" sx={{ width: { md: DRAWER_WIDTH }, flexShrink: { md: 0 } }}>
        <Drawer
          variant="temporary"
          open={mobileOpen}
          onClose={() => setMobileOpen(false)}
          ModalProps={{ keepMounted: true }}
          sx={{ display: { xs: "block", md: "none" }, "& .MuiDrawer-paper": { width: DRAWER_WIDTH, border: "none" } }}
        >
          {drawerContent}
        </Drawer>
        <Drawer
          variant="permanent"
          sx={{ display: { xs: "none", md: "block" }, "& .MuiDrawer-paper": { width: DRAWER_WIDTH, border: "none" } }}
          open
        >
          {drawerContent}
        </Drawer>
      </Box>

      {/* Main content */}
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          width: { md: `calc(100% - ${DRAWER_WIDTH}px)` },
          mt: { xs: "56px", md: 0 },
          minHeight: "100vh",
          bgcolor: "#f8fafc",
        }}
      >
        {children}
      </Box>
    </Box>
  );
}
