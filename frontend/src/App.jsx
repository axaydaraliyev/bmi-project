import { BarChart3, LayoutDashboard, Map, RadioTower, Settings } from "lucide-react";
import { useState } from "react";

import { useAuth } from "./auth/AuthContext.jsx";
import Layout from "./components/Layout.jsx";
import Analytics from "./pages/Analytics.jsx";
import BTSManagement from "./pages/BTSManagement.jsx";
import Dashboard from "./pages/Dashboard.jsx";
import LiveMonitoring from "./pages/LiveMonitoring.jsx";
import LoginPage from "./pages/LoginPage.jsx";
import SettingsPage from "./pages/SettingsPage.jsx";

const navItems = [
  { id: "dashboard", label: "Bosh panel", icon: LayoutDashboard },
  { id: "bts", label: "BTS boshqaruvi", icon: RadioTower },
  { id: "monitoring", label: "Jonli monitoring", icon: Map },
  { id: "analytics", label: "Tahlillar", icon: BarChart3 },
  { id: "settings", label: "Sozlamalar", icon: Settings }
];

function renderPage(activePage) {
  switch (activePage) {
    case "bts":
      return <BTSManagement />;
    case "monitoring":
      return <LiveMonitoring />;
    case "analytics":
      return <Analytics />;
    case "settings":
      return <SettingsPage />;
    default:
      return <Dashboard />;
  }
}

export default function App() {
  const [activePage, setActivePage] = useState("dashboard");
  const { isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    return <LoginPage />;
  }

  return (
    <Layout navItems={navItems} activePage={activePage} onNavigate={setActivePage}>
      {renderPage(activePage)}
    </Layout>
  );
}
