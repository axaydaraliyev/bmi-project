import { ShieldCheck } from "lucide-react";

export default function SettingsPage() {
  return (
    <div className="max-w-3xl rounded-lg border border-white/10 bg-panel p-5">
      <div className="mb-4 flex items-center gap-2">
        <ShieldCheck size={20} className="text-accent" />
        <h2 className="text-xl font-semibold">Tizim sozlamalari</h2>
      </div>
      <div className="grid gap-4 md:grid-cols-2">
        <Setting label="Muhit koeffitsiyenti" value="3.2" />
        <Setting label="Handover sezgirlik chegarasi" value="4 dB" />
        <Setting label="Ping-pong himoyasi" value="20 soniya" />
        <Setting label="API yangilanish oralig'i" value="8 soniya" />
      </div>
    </div>
  );
}

function Setting({ label, value }) {
  return (
    <div className="rounded-md bg-white/5 p-4">
      <p className="text-sm text-slate-400">{label}</p>
      <p className="mt-1 font-medium">{value}</p>
    </div>
  );
}
