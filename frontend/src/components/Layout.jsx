import { LogOut, RadioTower } from "lucide-react";

import { useAuth } from "../auth/AuthContext.jsx";

export default function Layout({ navItems, activePage, onNavigate, children }) {
  const { user, logout } = useAuth();

  return (
    <div className="min-h-screen bg-[#0b1019] text-slate-100">
      <aside className="fixed inset-y-0 left-0 z-20 hidden w-72 border-r border-white/10 bg-surface/95 px-5 py-6 lg:block">
        <div className="mb-8 flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-lg bg-accent/15 text-accent">
            <RadioTower size={24} />
          </div>
          <div>
            <h1 className="text-lg font-semibold leading-tight">M-39 tarmog'i</h1>
            <p className="text-xs text-slate-400">Qamrov monitoringi</p>
          </div>
        </div>

        <nav className="space-y-2">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = activePage === item.id;
            return (
              <button
                key={item.id}
                onClick={() => onNavigate(item.id)}
                className={`flex w-full items-center gap-3 rounded-md px-3 py-3 text-left text-sm transition ${
                  active
                    ? "bg-accent text-slate-950"
                    : "text-slate-300 hover:bg-white/10 hover:text-white"
                }`}
              >
                <Icon size={18} />
                {item.label}
              </button>
            );
          })}
        </nav>
      </aside>

      <main className="lg:pl-72">
        <header className="sticky top-0 z-10 border-b border-white/10 bg-[#0b1019]/90 px-4 py-4 backdrop-blur lg:px-8">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <p className="text-sm text-slate-400">Telekom simulyatsiya platformasi</p>
              <h2 className="text-xl font-semibold">M-39 mobil aloqa qamrovi</h2>
            </div>
            <div className="flex items-center gap-3">
              <span className="rounded-md border border-white/10 px-3 py-2 text-sm text-slate-300">
                {user?.username || "operator"}
              </span>
              <button
                onClick={logout}
                className="flex items-center gap-2 rounded-md bg-white/10 px-3 py-2 text-sm hover:bg-white/15"
              >
                <LogOut size={16} />
                Chiqish
              </button>
            </div>
          </div>
          <div className="mt-4 flex gap-2 overflow-x-auto lg:hidden">
            {navItems.map((item) => {
              const Icon = item.icon;
              return (
                <button
                  key={item.id}
                  onClick={() => onNavigate(item.id)}
                  className={`flex items-center gap-2 whitespace-nowrap rounded-md px-3 py-2 text-sm ${
                    activePage === item.id ? "bg-accent text-slate-950" : "bg-white/10 text-slate-200"
                  }`}
                >
                  <Icon size={16} />
                  {item.label}
                </button>
              );
            })}
          </div>
        </header>
        <section className="px-4 py-6 lg:px-8">{children}</section>
      </main>
    </div>
  );
}
