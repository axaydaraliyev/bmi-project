import { Pause, Play, Route } from "lucide-react";
import { useEffect, useMemo, useState } from "react";

import api from "../api/client";
import MapView from "../components/MapView.jsx";

const route = [
  [41.2995, 69.2401],
  [40.9983, 68.789],
  [40.7971, 68.6617],
  [40.4897, 68.7842],
  [40.125, 67.88],
  [39.93, 67.18],
  [39.6542, 66.9597]
];

const qualityLabels = {
  good: "yaxshi",
  weak: "zaif",
  dead_zone: "signal yo'q zona"
};

const handoverReasonLabels = {
  no_active_bts: "faol BTS yo'q",
  already_connected_to_best: "eng yaxshi BTSga ulangan",
  ping_pong_guard_active: "ping-pong himoyasi faol",
  initial_attach: "boshlang'ich ulanish",
  current_bts_unavailable: "joriy BTS mavjud emas",
  better_neighbor_signal: "qo'shni BTS signali kuchliroq",
  hysteresis_not_met: "handover sharti bajarilmadi"
};

export default function LiveMonitoring() {
  const [bts, setBts] = useState([]);
  const [vehicles, setVehicles] = useState([]);
  const [running, setRunning] = useState(false);
  const [routeIndex, setRouteIndex] = useState(0);
  const [lastSignal, setLastSignal] = useState(null);
  const [lastHandover, setLastHandover] = useState(null);

  const simulatedVehicle = useMemo(() => {
    const [latitude, longitude] = route[routeIndex % route.length];
    return { id: 1, name: "M39 test transporti", latitude, longitude, speed: 82 };
  }, [routeIndex]);

  const load = async () => {
    const [btsRes, vehiclesRes] = await Promise.all([api.get("/bts"), api.get("/vehicles")]);
    setBts(btsRes.data);
    setVehicles(vehiclesRes.data.length ? vehiclesRes.data : [simulatedVehicle]);
  };

  useEffect(() => {
    load();
  }, []);

  useEffect(() => {
    if (!running) return undefined;
    const timer = setInterval(async () => {
      const next = (routeIndex + 1) % route.length;
      const [latitude, longitude] = route[next];
      setRouteIndex(next);
      const { data } = await api.post("/vehicles/location", {
        id: 1,
        name: "M39 test transporti",
        latitude,
        longitude,
        speed: 82
      });
      setLastSignal(data.signal);
      setLastHandover(data.handover);
      await load();
    }, 3500);
    return () => clearInterval(timer);
  }, [running, routeIndex]);

  return (
    <div className="space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-2xl font-semibold">Jonli monitoring</h2>
          <p className="text-sm text-slate-400">Transport harakati, BTS tanlash va handover simulyatsiyasi</p>
        </div>
        <button
          onClick={() => setRunning((value) => !value)}
          className={`flex items-center gap-2 rounded-md px-4 py-2 font-medium ${
            running ? "bg-warning text-slate-950" : "bg-accent text-slate-950"
          }`}
        >
          {running ? <Pause size={16} /> : <Play size={16} />}
          {running ? "Simulyatsiyani pauza qilish" : "Simulyatsiyani boshlash"}
        </button>
      </div>

      <div className="grid gap-5 xl:grid-cols-[1.4fr_.8fr]">
        <MapView bts={bts} vehicles={vehicles.length ? vehicles : [simulatedVehicle]} height="650px" />
        <div className="space-y-4">
          <div className="rounded-lg border border-white/10 bg-panel p-5">
            <div className="mb-4 flex items-center gap-2">
              <Route size={18} className="text-accent" />
              <h3 className="font-semibold">Simulyatsiya holati</h3>
            </div>
            <dl className="space-y-3 text-sm">
              <div className="flex justify-between gap-3">
                <dt className="text-slate-400">Yo'nalish nuqtasi</dt>
                <dd>{routeIndex + 1} / {route.length}</dd>
              </div>
              <div className="flex justify-between gap-3">
                <dt className="text-slate-400">Signal</dt>
                <dd>{lastSignal ? `${lastSignal.signal_strength} dBm` : "Namuna yo'q"}</dd>
              </div>
              <div className="flex justify-between gap-3">
                <dt className="text-slate-400">Sifat</dt>
                <dd>{qualityLabels[lastSignal?.quality] || "noma'lum"}</dd>
              </div>
              <div className="flex justify-between gap-3">
                <dt className="text-slate-400">Eng yaxshi BTS</dt>
                <dd>{lastSignal?.best_bts?.name || "yo'q"}</dd>
              </div>
              <div className="flex justify-between gap-3">
                <dt className="text-slate-400">Handover</dt>
                <dd>
                  {lastHandover?.handover
                    ? "ishga tushdi"
                    : handoverReasonLabels[lastHandover?.reason] || "tekshirilmagan"}
                </dd>
              </div>
            </dl>
          </div>

          <div className="rounded-lg border border-white/10 bg-panel p-5">
            <h3 className="mb-3 font-semibold">Qo'shni BTS signallari</h3>
            <div className="space-y-2">
              {(lastSignal?.candidates || []).slice(0, 5).map((candidate) => (
                <div key={candidate.bts_id} className="rounded-md bg-white/5 p-3 text-sm">
                  <div className="flex justify-between gap-3">
                    <span>{candidate.bts_name}</span>
                    <span className="text-accent">{candidate.signal_strength} dBm</span>
                  </div>
                  <div className="mt-1 text-xs text-slate-400">
                    {candidate.distance_km} km - {qualityLabels[candidate.quality] || candidate.quality}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
