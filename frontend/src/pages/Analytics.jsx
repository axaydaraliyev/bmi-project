import { useEffect, useState } from "react";

import api from "../api/client";
import { BTSLoadChart, SignalLineChart } from "../components/SignalChart.jsx";

export default function Analytics() {
  const [coverage, setCoverage] = useState(null);
  const [handover, setHandover] = useState(null);
  const [load, setLoad] = useState([]);

  useEffect(() => {
    const fetchData = async () => {
      const [coverageRes, handoverRes, loadRes] = await Promise.all([
        api.get("/analytics/coverage"),
        api.get("/analytics/handover"),
        api.get("/analytics/bts-load")
      ]);
      setCoverage(coverageRes.data);
      setHandover(handoverRes.data);
      setLoad(loadRes.data);
    };
    fetchData();
  }, []);

  return (
    <div className="space-y-5">
      <div>
        <h2 className="text-2xl font-semibold">Tahlillar</h2>
        <p className="text-sm text-slate-400">Qamrov, signal yo'q zonalar, BTS yuklamasi va handover statistikasi</p>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <Metric label="Qamrov" value={`${coverage?.coverage_percentage ?? 0}%`} />
        <Metric label="Zaif signal zonalari" value={`${coverage?.weak_zone_percentage ?? 0}%`} />
        <Metric label="Signal yo'q zonalar" value={`${coverage?.dead_zone_percentage ?? 0}%`} />
      </div>

      <div className="grid gap-5 xl:grid-cols-2">
        <Panel title="M-39 yo'nalishidagi signal">
          <SignalLineChart samples={coverage?.samples || []} />
        </Panel>
        <Panel title="BTSdan foydalanish">
          <BTSLoadChart load={load} />
        </Panel>
      </div>

      <div className="rounded-lg border border-white/10 bg-panel">
        <div className="border-b border-white/10 px-4 py-3">
          <h3 className="font-semibold">So'nggi handover jurnallari</h3>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-white/5 text-slate-300">
              <tr>
                <th className="px-4 py-3">Transport</th>
                <th className="px-4 py-3">Oldingi BTS</th>
                <th className="px-4 py-3">Yangi BTS</th>
                <th className="px-4 py-3">Vaqt</th>
              </tr>
            </thead>
            <tbody>
              {(handover?.recent || []).map((log) => (
                <tr key={log.id} className="border-t border-white/10">
                  <td className="px-4 py-3">{log.vehicle_id}</td>
                  <td className="px-4 py-3">{log.old_bts || "yo'q"}</td>
                  <td className="px-4 py-3">{log.new_bts}</td>
                  <td className="px-4 py-3 text-slate-300">{new Date(log.timestamp).toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

function Metric({ label, value }) {
  return (
    <div className="rounded-lg border border-white/10 bg-panel p-4">
      <p className="text-sm text-slate-400">{label}</p>
      <p className="mt-2 text-2xl font-semibold text-accent">{value}</p>
    </div>
  );
}

function Panel({ title, children }) {
  return (
    <div className="rounded-lg border border-white/10 bg-panel p-4">
      <h3 className="mb-4 font-semibold">{title}</h3>
      <div className="h-80">{children}</div>
    </div>
  );
}
