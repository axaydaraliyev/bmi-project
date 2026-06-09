import { Plus, Power, PowerOff, Save, Trash2 } from "lucide-react";
import { useEffect, useState } from "react";

import api from "../api/client";
import MapView from "../components/MapView.jsx";

const emptyForm = {
  name: "",
  latitude: "",
  longitude: "",
  radius: 20,
  frequency: 1800,
  transmission_power: 46,
  status: "active"
};

const statusLabels = {
  active: "faol",
  inactive: "o'chirilgan"
};

export default function BTSManagement() {
  const [stations, setStations] = useState([]);
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  const load = async () => {
    try {
      setError("");
      const { data } = await api.get("/bts");
      setStations(data);
    } catch (err) {
      setError("BTS ro'yxatini yuklab bo'lmadi");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const submit = async (event) => {
    event.preventDefault();
    setError("");
    setSaving(true);
    try {
      if (editingId) {
        await api.put(`/bts/${editingId}`, form);
      } else {
        await api.post("/bts", form);
      }
      setForm(emptyForm);
      setEditingId(null);
      await load();
    } catch (err) {
      setError(err.response?.data?.error || "BTSni saqlab bo'lmadi");
    } finally {
      setSaving(false);
    }
  };

  const edit = (station) => {
    setEditingId(station.id);
    setForm(station);
  };

  const remove = async (id) => {
    try {
      setError("");
      await api.delete(`/bts/${id}`);
      await load();
    } catch (err) {
      setError("BTSni o'chirib bo'lmadi");
    }
  };

  const setStatus = async (station, status) => {
    try {
      setError("");
      await api.put(`/bts/${station.id}/status`, { status });
      await load();
    } catch (err) {
      setError(err.response?.data?.error || "BTS holatini o'zgartirib bo'lmadi");
    }
  };

  return (
    <div className="grid gap-5 xl:grid-cols-[420px_1fr]">
      <div className="rounded-lg border border-white/10 bg-panel p-5">
        <div className="mb-4 flex items-center gap-2">
          <Plus size={18} className="text-accent" />
          <h2 className="text-lg font-semibold">{editingId ? "BTSni yangilash" : "BTS yaratish"}</h2>
        </div>
        <form onSubmit={submit} className="space-y-3">
          {[
            ["name", "Nomi"],
            ["latitude", "Kenglik"],
            ["longitude", "Uzunlik"],
            ["radius", "Radius km"],
            ["frequency", "Chastota MHz"],
            ["transmission_power", "Uzatuvchi quvvati dBm"]
          ].map(([key, label]) => (
            <label key={key} className="block text-sm">
              <span className="mb-1 block text-slate-300">{label}</span>
              <input
                value={form[key]}
                onChange={(event) => setForm({ ...form, [key]: event.target.value })}
                className="w-full rounded-md border border-white/10 bg-white/5 px-3 py-2 outline-none focus:border-accent"
              />
            </label>
          ))}
          <label className="block text-sm">
            <span className="mb-1 block text-slate-300">Holati</span>
            <select
              value={form.status}
              onChange={(event) => setForm({ ...form, status: event.target.value })}
              className="w-full rounded-md border border-white/10 bg-white/5 px-3 py-2 outline-none focus:border-accent"
            >
              <option value="active">faol</option>
              <option value="inactive">o'chirilgan</option>
            </select>
          </label>
          {error && <p className="rounded-md bg-danger/15 px-3 py-2 text-sm text-red-200">{error}</p>}
          <button
            disabled={saving}
            className="flex w-full items-center justify-center gap-2 rounded-md bg-accent px-4 py-2 font-medium text-slate-950 hover:bg-emerald-300 disabled:cursor-not-allowed disabled:opacity-60"
          >
            <Save size={16} />
            {saving ? "Saqlanmoqda..." : "BTSni saqlash"}
          </button>
        </form>
      </div>

      <div className="space-y-5">
        <MapView bts={stations} height="420px" />
        <div className="overflow-hidden rounded-lg border border-white/10 bg-panel">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="bg-white/5 text-slate-300">
                <tr>
                  <th className="px-4 py-3">Nomi</th>
                  <th className="px-4 py-3">Joylashuv</th>
                  <th className="px-4 py-3">Radius</th>
                  <th className="px-4 py-3">Holati</th>
                  <th className="px-4 py-3">Amallar</th>
                </tr>
              </thead>
              <tbody>
                {loading && (
                  <tr>
                    <td colSpan="5" className="px-4 py-6 text-center text-slate-400">
                      BTS ma'lumotlari yuklanmoqda...
                    </td>
                  </tr>
                )}
                {stations.map((station) => (
                  <tr key={station.id} className="border-t border-white/10">
                    <td className="px-4 py-3 font-medium">{station.name}</td>
                    <td className="px-4 py-3 text-slate-300">{station.latitude}, {station.longitude}</td>
                    <td className="px-4 py-3">{station.radius} km</td>
                    <td className="px-4 py-3">
                      <span className="rounded bg-white/10 px-2 py-1 text-xs">
                        {statusLabels[station.status] || station.status}
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <div className="flex gap-2">
                        <button onClick={() => edit(station)} className="rounded-md bg-white/10 px-3 py-2 hover:bg-white/15">
                          Tahrirlash
                        </button>
                        {station.status === "active" ? (
                          <button
                            onClick={() => setStatus(station, "inactive")}
                            className="flex items-center gap-2 rounded-md bg-warning/20 px-3 py-2 text-amber-100 hover:bg-warning/30"
                          >
                            <PowerOff size={16} />
                            Disable BTS
                          </button>
                        ) : (
                          <button
                            onClick={() => setStatus(station, "active")}
                            className="flex items-center gap-2 rounded-md bg-accent/20 px-3 py-2 text-emerald-100 hover:bg-accent/30"
                          >
                            <Power size={16} />
                            Enable BTS
                          </button>
                        )}
                        <button onClick={() => remove(station.id)} className="rounded-md bg-danger/20 px-3 py-2 text-red-100 hover:bg-danger/30">
                          <Trash2 size={16} />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
