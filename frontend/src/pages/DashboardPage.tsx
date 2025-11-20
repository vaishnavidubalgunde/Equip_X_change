import { useEffect, useState } from "react";

import { useAuth } from "../state/AuthContext";
import { apiClient } from "../utils/apiClient";

interface ImpactSummary {
  global: {
    total_co2_saved: number | null;
    total_water_saved: number | null;
    total_metal_saved: number | null;
  };
  user: {
    total_co2_saved: number | null;
    total_water_saved: number | null;
    total_metal_saved: number | null;
  };
}

export const DashboardPage = () => {
  const { user } = useAuth();
  const [impact, setImpact] = useState<ImpactSummary | null>(null);

  useEffect(() => {
    apiClient
      .get<ImpactSummary>("/api/sustainability/summary/")
      .then((res) => setImpact(res.data))
      .catch(() => undefined);
  }, []);

  const global = impact?.global;
  const mine = impact?.user;

  return (
    <div className="space-y-6">
      <section className="grid gap-4 md:grid-cols-[2fr,1.5fr]">
        <div className="glass-card px-5 py-4">
          <div className="mb-2 flex items-center justify-between">
            <div>
              <h2 className="text-sm font-semibold text-slate-50">Welcome back</h2>
              <p className="text-xs text-slate-400">
                {user?.username}, here is a snapshot of your trust signals and reuse impact.
              </p>
            </div>
            <div className="flex flex-col items-end text-right">
              <span className="text-[11px] uppercase tracking-wide text-slate-400">
                Trust status
              </span>
              <span className="mt-0.5 inline-flex items-center gap-1 rounded-full bg-emerald-500/10 px-2 py-0.5 text-[11px] font-medium text-emerald-300">
                <span className="h-1.5 w-1.5 rounded-full bg-emerald-400" />
                {user?.is_verified ? "Verified profile" : "Verification pending"}
              </span>
            </div>
          </div>

          <div className="mt-4 grid gap-3 text-xs text-slate-300 md:grid-cols-3">
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-[11px] text-slate-400">Role</div>
              <div className="mt-1 text-sm font-semibold capitalize text-slate-50">
                {user?.role || "renter"}
              </div>
              <div className="mt-1 text-[11px] text-slate-500">
                Owners can list equipment, renters can book, hubs coordinate pickup.
              </div>
            </div>
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-[11px] text-slate-400">Rating</div>
              <div className="mt-1 text-sm font-semibold text-slate-50">
                {user?.rating?.toFixed(1) ?? "0.0"} / 5.0
              </div>
              <div className="mt-1 text-[11px] text-slate-500">
                Reviews from past rentals help others trust you.
              </div>
            </div>
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-[11px] text-slate-400">Impact profile</div>
              <div className="mt-1 text-sm font-semibold text-emerald-300">
                {mine?.total_co2_saved ? mine.total_co2_saved.toFixed(1) : "0.0"} kg CO
              </div>
              <div className="mt-1 text-[11px] text-slate-500">
                Estimated emissions avoided by renting instead of buying new.
              </div>
            </div>
          </div>
        </div>

        <div className="glass-card px-5 py-4">
          <h2 className="text-sm font-semibold text-slate-50">Platform impact</h2>
          <p className="mt-1 text-xs text-slate-400">
            Every successful rental adds to your community&apos;s circular footprint.
          </p>

          <div className="mt-4 space-y-3 text-xs">
            <div className="flex items-center justify-between">
              <span className="text-slate-300">CO saved</span>
              <span className="font-semibold text-emerald-300">
                {global?.total_co2_saved ? global.total_co2_saved.toFixed(1) : "0.0"} kg
              </span>
            </div>
            <div className="relative h-1.5 overflow-hidden rounded-full bg-slate-800">
              <div
                className="h-full rounded-full bg-gradient-to-r from-emerald-400 to-sky-400"
                style={{ width: `${Math.min(100, (global?.total_co2_saved || 0) / 5)}%` }}
              />
            </div>

            <div className="flex items-center justify-between">
              <span className="text-slate-300">Water saved</span>
              <span className="font-semibold text-sky-300">
                {global?.total_water_saved ? global.total_water_saved.toFixed(1) : "0.0"} L
              </span>
            </div>
            <div className="relative h-1.5 overflow-hidden rounded-full bg-slate-800">
              <div
                className="h-full rounded-full bg-gradient-to-r from-sky-400 to-indigo-400"
                style={{ width: `${Math.min(100, (global?.total_water_saved || 0) / 50)}%` }}
              />
            </div>

            <div className="flex items-center justify-between">
              <span className="text-slate-300">Metal saved</span>
              <span className="font-semibold text-fuchsia-300">
                {global?.total_metal_saved ? global.total_metal_saved.toFixed(1) : "0.0"} kg
              </span>
            </div>
            <div className="relative h-1.5 overflow-hidden rounded-full bg-slate-800">
              <div
                className="h-full rounded-full bg-gradient-to-r from-fuchsia-400 to-rose-400"
                style={{ width: `${Math.min(100, (global?.total_metal_saved || 0) / 2)}%` }}
              />
            </div>
          </div>
        </div>
      </section>

      <section className="glass-card px-5 py-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-sm font-semibold text-slate-50">Next steps</h2>
            <p className="mt-1 text-xs text-slate-400">
              List an item you rarely use or book what you need for your next project.
            </p>
          </div>
          <div className="flex flex-wrap gap-2 text-xs">
            <a
              href="/listings/new"
              className="btn-primary px-3 py-1.5"
            >
              Create a listing
            </a>
            <a
              href="/listings"
              className="rounded-full border border-slate-700/70 bg-slate-900/60 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-slate-800/80"
            >
              Browse nearby equipment
            </a>
          </div>
        </div>
      </section>
    </div>
  );
};
