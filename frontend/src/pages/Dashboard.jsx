import { Activity, RefreshCcw } from "lucide-react";
import { useEffect, useState } from "react";

import api from "../api/client";
import MapView from "../components/MapView.jsx";
import { SignalLineChart } from "../components/SignalChart.jsx";
import StatsCards from "../components/StatsCards.jsx";

export default function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [bts, setBts] = useState([]);
  const [vehicles, setVehicles] = useState([]);
  const [coverage, setCoverage] = useState(null);
  const [loading, setLoading] = useState(false);

  const load = async () => {
    setLoading(true);
    const [summaryRes, btsRes, vehiclesRes, coverageRes] = await Promise.all([
      api.get("/analytics/summary"),
      api.get("/bts"),
      api.get("/vehicles"),
      api.get("/analytics/coverage")
    ]);
    setSummary(summaryRes.data);
    setBts(btsRes.data);
    setVehicles(vehiclesRes.data);
    setCoverage(coverageRes.data);
    setLoading(false);
  };

  useEffect(() => {
    load();
    const timer = setInterval(load, 8000);
    return () => clearInterval(timer);
  }, []);

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-2xl font-semibold">Jonli bosh panel</h2>
          <p className="text-sm text-slate-400">BTS qamrovi, signal sifati va handover umumiy ko'rinishi</p>
        </div>
        <button onClick={load} className="flex items-center gap-2 rounded-md bg-white/10 px-3 py-2 text-sm hover:bg-white/15">
          <RefreshCcw size={16} className={loading ? "animate-spin" : ""} />
          Yangilash
        </button>
      </div>

      <StatsCards summary={summary} />

      <div className="grid gap-5 xl:grid-cols-[1.45fr_.9fr]">
        <MapView bts={bts} vehicles={vehicles} height="560px" />
        <div className="rounded-lg border border-white/10 bg-panel p-4">
          <div className="mb-4 flex items-center gap-2">
            <Activity size={18} className="text-accent" />
            <h3 className="font-semibold">Yo'nalish bo'yicha signal namunalar</h3>
          </div>
          <div className="h-[500px]">
            <SignalLineChart samples={coverage?.samples || []} />
          </div>
        </div>
      </div>
    </div>
  );
}
