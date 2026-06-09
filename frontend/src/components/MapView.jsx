import L from "leaflet";
import "leaflet.heat";
import { useEffect, useMemo, useState } from "react";
import { Circle, MapContainer, Marker, Polyline, Popup, TileLayer, useMap } from "react-leaflet";

import api from "../api/client";
import { getSocket } from "../api/socket";

const route = [
  [41.2995, 69.2401],
  [40.9983, 68.789],
  [40.7971, 68.6617],
  [40.4897, 68.7842],
  [40.125, 67.88],
  [39.93, 67.18],
  [39.6542, 66.9597]
];

const towerIcon = L.divIcon({
  className: "",
  html: '<div style="width:18px;height:18px;border-radius:4px;background:#38bdf8;border:2px solid white;box-shadow:0 0 18px rgba(56,189,248,.7)"></div>',
  iconSize: [18, 18]
});

const inactiveTowerIcon = L.divIcon({
  className: "",
  html: '<div style="width:18px;height:18px;border-radius:4px;background:#ef4444;border:2px solid white;box-shadow:0 0 18px rgba(239,68,68,.75)"></div>',
  iconSize: [18, 18]
});

const vehicleIcon = L.divIcon({
  className: "vehicle-marker",
  iconSize: [18, 18]
});

const searchIcon = L.divIcon({
  className: "",
  html: '<div style="width:22px;height:22px;border-radius:999px;background:#f59e0b;border:3px solid white;box-shadow:0 0 20px rgba(245,158,11,.85)"></div>',
  iconSize: [22, 22]
});

export default function MapView({ bts = [], vehicles = [], height = "620px", showHeatmap = false }) {
  const [selectedResult, setSelectedResult] = useState(null);
  const routeSelected = selectedResult?.type === "route";

  return (
    <div className="overflow-hidden rounded-lg border border-white/10" style={{ height }}>
      <MapContainer center={[40.45, 68.05]} zoom={7} scrollWheelZoom>
        <MapSearchControl onSelect={setSelectedResult} />
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        {showHeatmap && <SignalHeatmapLayer />}
        <Polyline
          positions={route}
          pathOptions={{
            color: routeSelected ? "#f59e0b" : "#18c6a7",
            weight: routeSelected ? 7 : 5,
            opacity: 0.88
          }}
        />
        {bts.map((station) => (
          <Marker
            key={station.id}
            position={[station.latitude, station.longitude]}
            icon={station.status === "active" ? towerIcon : inactiveTowerIcon}
          >
            <Popup>
              <strong>{station.name}</strong>
              <br />
              Holati: {station.status}
              <br />
              Radius: {station.radius} km
              <br />
              Quvvat: {station.transmission_power} dBm
            </Popup>
            <Circle
              center={[station.latitude, station.longitude]}
              radius={station.radius * 1000}
              pathOptions={{
                color: station.status === "active" ? "#f43f5e" : "#ef4444",
                fillColor: station.status === "active" ? "#f43f5e" : "#ef4444",
                fillOpacity: 0.15,
                weight: 2
              }}
            />
          </Marker>
        ))}
        {vehicles.map((vehicle) => (
          <Marker key={vehicle.id} position={[vehicle.latitude, vehicle.longitude]} icon={vehicleIcon}>
            <Popup>
              <strong>{vehicle.name}</strong>
              <br />
              Tezlik: {vehicle.speed} km/soat
              <br />
              Joriy BTS: {vehicle.current_bts || "Yo'q"}
            </Popup>
          </Marker>
        ))}
        {selectedResult?.center && selectedResult.type !== "route" && (
          <Marker position={selectedResult.center} icon={searchIcon}>
            <Popup>
              <strong>{selectedResult.title}</strong>
              <br />
              {selectedResult.description}
            </Popup>
          </Marker>
        )}
      </MapContainer>
    </div>
  );
}

function SignalHeatmapLayer() {
  const map = useMap();
  const [samples, setSamples] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const points = useMemo(
    () => samples.map((sample) => [sample.latitude, sample.longitude, sample.intensity]),
    [samples]
  );

  const loadHeatmap = async () => {
    try {
      setError("");
      const { data } = await api.get("/coverage/heatmap");
      setSamples(data.samples || []);
    } catch (err) {
      setError("Heatmap ma'lumotlarini yuklab bo'lmadi");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadHeatmap();
    const timer = setInterval(loadHeatmap, 10000);
    const socket = getSocket();

    socket.on("coverage:heatmap", (payload) => {
      setSamples(payload.samples || []);
      setLoading(false);
      setError("");
    });

    return () => {
      clearInterval(timer);
      socket.off("coverage:heatmap");
    };
  }, []);

  useEffect(() => {
    if (!points.length) return undefined;

    const layer = L.heatLayer(points, {
      radius: 34,
      blur: 26,
      maxZoom: 11,
      minOpacity: 0.36,
      gradient: {
        0.2: "#ef4444",
        0.45: "#f97316",
        0.68: "#facc15",
        1.0: "#22c55e"
      }
    });
    layer.addTo(map);

    return () => {
      map.removeLayer(layer);
    };
  }, [map, points]);

  return (
    <div className="leaflet-bottom leaflet-left z-[1000] m-3">
      <div className="leaflet-control rounded-lg border border-white/10 bg-surface/95 p-3 text-xs text-slate-200 shadow-glow backdrop-blur">
        {loading && <p>Heatmap yuklanmoqda...</p>}
        {error && <p className="text-red-200">{error}</p>}
        {!loading && !error && (
          <div className="space-y-2">
            <p className="font-medium">Signal heatmap</p>
            <div className="grid grid-cols-4 gap-2">
              <Legend color="#22c55e" label="excellent" />
              <Legend color="#facc15" label="medium" />
              <Legend color="#f97316" label="weak" />
              <Legend color="#ef4444" label="dead" />
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function Legend({ color, label }) {
  return (
    <span className="flex items-center gap-1">
      <span className="h-2.5 w-2.5 rounded-full" style={{ background: color }} />
      {label}
    </span>
  );
}

function MapSearchControl({ onSelect }) {
  const map = useMap();
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [message, setMessage] = useState("");

  const selectResult = (result) => {
    onSelect(result);
    if (result.bounds) {
      map.fitBounds(result.bounds, { padding: [30, 30] });
    } else if (result.center) {
      map.setView(result.center, 10);
    }
  };

  const search = async (event) => {
    event.preventDefault();
    const cleanQuery = query.trim();
    if (cleanQuery.length < 2) {
      setMessage("Kamida 2 ta belgi kiriting");
      setResults([]);
      return;
    }

    try {
      setMessage("");
      const { data } = await api.get("/search", { params: { q: cleanQuery } });
      setResults(data.results || []);
      if (!data.results?.length) {
        setMessage("Natija topilmadi");
        return;
      }
      selectResult(data.results[0]);
    } catch (error) {
      setMessage("Qidiruvda xatolik yuz berdi");
      setResults([]);
    }
  };

  return (
    <div
      className="leaflet-top leaflet-left z-[1000] m-3 w-[min(360px,calc(100%-24px))]"
      onClick={(event) => event.stopPropagation()}
      onMouseDown={(event) => event.stopPropagation()}
    >
      <form onSubmit={search} className="leaflet-control rounded-lg border border-white/10 bg-surface/95 p-3 shadow-glow backdrop-blur">
        <div className="flex gap-2">
          <input
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            className="min-w-0 flex-1 rounded-md border border-white/10 bg-white/5 px-3 py-2 text-sm text-white outline-none focus:border-accent"
          />
          <button className="rounded-md bg-accent px-3 py-2 text-sm font-medium text-slate-950 hover:bg-emerald-300">
            Qidirish
          </button>
        </div>
        {message && <p className="mt-2 text-xs text-slate-300">{message}</p>}
        {results.length > 0 && (
          <div className="mt-2 max-h-44 space-y-1 overflow-y-auto">
            {results.map((result) => (
              <button
                key={`${result.type}-${result.title}`}
                type="button"
                onClick={() => selectResult(result)}
                className="block w-full rounded-md px-2 py-2 text-left text-sm text-slate-100 hover:bg-white/10"
              >
                <span className="block font-medium">{result.title}</span>
                <span className="block text-xs text-slate-400">{result.description}</span>
              </button>
            ))}
          </div>
        )}
      </form>
    </div>
  );
}
