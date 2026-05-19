import { RadioTower } from "lucide-react";
import { useState } from "react";

import { useAuth } from "../auth/AuthContext.jsx";

const authErrorLabels = {
  "Invalid credentials": "Login yoki parol noto'g'ri",
  "Username/email and password are required": "Login/email va parol kiritilishi kerak",
  "User already exists": "Bunday foydalanuvchi allaqachon mavjud"
};

export default function LoginPage() {
  const auth = useAuth();
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({
    username: "admin",
    email: "admin@m39.local",
    password: "admin123"
  });
  const [error, setError] = useState("");

  const submit = async (event) => {
    event.preventDefault();
    setError("");
    try {
      if (mode === "login") {
        await auth.login(form.username, form.password);
      } else {
        await auth.register(form);
      }
    } catch (err) {
      const message = err.response?.data?.error;
      setError(authErrorLabels[message] || message || "Tizimga kirishda xatolik yuz berdi");
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-[#0b1019] px-4">
      <div className="w-full max-w-md rounded-lg border border-white/10 bg-panel p-7 shadow-glow">
        <div className="mb-7 flex items-center gap-3">
          <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-accent/15 text-accent">
            <RadioTower size={26} />
          </div>
          <div>
            <h1 className="text-xl font-semibold text-white">M-39 tarmoq monitoringi</h1>
            <p className="text-sm text-slate-400">Telekom operatsiyalar boshqaruv paneli</p>
          </div>
        </div>

        <div className="mb-5 grid grid-cols-2 rounded-md bg-white/5 p-1">
          <button
            className={`rounded px-3 py-2 text-sm ${mode === "login" ? "bg-accent text-slate-950" : "text-slate-300"}`}
            onClick={() => setMode("login")}
          >
            Kirish
          </button>
          <button
            className={`rounded px-3 py-2 text-sm ${mode === "register" ? "bg-accent text-slate-950" : "text-slate-300"}`}
            onClick={() => setMode("register")}
          >
            Ro'yxatdan o'tish
          </button>
        </div>

        <form onSubmit={submit} className="space-y-4">
          <label className="block text-sm">
            <span className="mb-1 block text-slate-300">Foydalanuvchi nomi</span>
            <input
              value={form.username}
              onChange={(event) => setForm({ ...form, username: event.target.value })}
              className="w-full rounded-md border border-white/10 bg-white/5 px-3 py-2 outline-none focus:border-accent"
            />
          </label>
          {mode === "register" && (
            <label className="block text-sm">
              <span className="mb-1 block text-slate-300">Email</span>
              <input
                type="email"
                value={form.email}
                onChange={(event) => setForm({ ...form, email: event.target.value })}
                className="w-full rounded-md border border-white/10 bg-white/5 px-3 py-2 outline-none focus:border-accent"
              />
            </label>
          )}
          <label className="block text-sm">
            <span className="mb-1 block text-slate-300">Parol</span>
            <input
              type="password"
              value={form.password}
              onChange={(event) => setForm({ ...form, password: event.target.value })}
              className="w-full rounded-md border border-white/10 bg-white/5 px-3 py-2 outline-none focus:border-accent"
            />
          </label>
          {error && <p className="rounded-md bg-danger/15 px-3 py-2 text-sm text-red-200">{error}</p>}
          <button className="w-full rounded-md bg-accent px-4 py-2 font-medium text-slate-950 hover:bg-emerald-300">
            {mode === "login" ? "Tizimga kirish" : "Hisob yaratish"}
          </button>
        </form>
      </div>
    </div>
  );
}
