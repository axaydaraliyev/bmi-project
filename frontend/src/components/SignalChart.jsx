import {
  BarElement,
  CategoryScale,
  Chart as ChartJS,
  Legend,
  LineElement,
  LinearScale,
  PointElement,
  Tooltip
} from "chart.js";
import { Bar, Line } from "react-chartjs-2";

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, BarElement, Tooltip, Legend);

const options = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { labels: { color: "#cbd5e1" } }
  },
  scales: {
    x: { ticks: { color: "#94a3b8" }, grid: { color: "rgba(148, 163, 184, 0.1)" } },
    y: { ticks: { color: "#94a3b8" }, grid: { color: "rgba(148, 163, 184, 0.1)" } }
  }
};

export function SignalLineChart({ samples }) {
  const labels = samples?.map((sample, index) => `P${index + 1}`) || [];
  const data = {
    labels,
    datasets: [
      {
        label: "Signal dBm",
        data: samples?.map((sample) => sample.signal_strength) || [],
        borderColor: "#18c6a7",
        backgroundColor: "rgba(24, 198, 167, 0.18)",
        tension: 0.35
      }
    ]
  };
  return <Line options={options} data={data} />;
}

export function BTSLoadChart({ load }) {
  const data = {
    labels: load?.map((item) => item.bts_name) || [],
    datasets: [
      {
        label: "Ulangan transportlar",
        data: load?.map((item) => item.vehicle_count) || [],
        backgroundColor: "#38bdf8"
      }
    ]
  };
  return <Bar options={options} data={data} />;
}
