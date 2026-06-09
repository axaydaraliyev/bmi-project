export default function StatsCards({ summary }) {
  const stats = [
    { label: "Faol BTS", value: summary?.active_bts ?? 0, tone: "text-accent" },
    { label: "O'chirilgan BTS", value: summary?.inactive_bts ?? 0, tone: "text-red-300" },
    { label: "Transportlar", value: summary?.vehicle_count ?? 0, tone: "text-sky-300" },
    { label: "Qamrov", value: `${summary?.coverage_percentage ?? 0}%`, tone: "text-emerald-300" },
    { label: "Handoverlar", value: summary?.handover_count ?? 0, tone: "text-warning" },
    { label: "O'rtacha signal", value: `${summary?.average_signal ?? 0} dBm`, tone: "text-violet-300" }
  ];

  return (
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-6">
      {stats.map((stat) => (
        <div key={stat.label} className="rounded-lg border border-white/10 bg-panel p-4 shadow-glow">
          <p className="text-sm text-slate-400">{stat.label}</p>
          <p className={`mt-2 text-2xl font-semibold ${stat.tone}`}>{stat.value}</p>
        </div>
      ))}
    </div>
  );
}
