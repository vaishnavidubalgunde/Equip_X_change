import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { apiClient } from "../../utils/apiClient";

export interface Listing {
  id: number;
  title: string;
  description: string;
  category: string;
  price_per_day: string;
  location_text: string;
  pickup_type: string;
  condition_report?: {
    label: string;
    confidence: number;
    suggestions: string[];
  } | null;
  blockchain_hash?: string;
}

const categoryLabels: Record<string, string> = {
  construction: "Construction",
  events: "Events",
  tools: "Tools",
  other: "Other",
};

export const ListingsPage = () => {
  const [items, setItems] = useState<Listing[]>([]);
  const [loading, setLoading] = useState(true);
  const [location, setLocation] = useState("");
  const [category, setCategory] = useState<string>("");

  useEffect(() => {
    loadListings();
  }, []);

  const loadListings = async () => {
    setLoading(true);
    try {
      const params: Record<string, string> = {};
      if (location) params.location = location;
      if (category) params.category = category;
      const res = await apiClient.get<Listing[]>("/api/listings/", { params });
      setItems(res.data);
    } finally {
      setLoading(false);
    }
  };

  const healthBadge = (listing: Listing) => {
    const report = listing.condition_report;
    if (!report) return null;
    const base = "inline-flex items-center gap-1 rounded-full px-2 py-0.5 text-[10px] font-medium";
    const color =
      report.label === "Excellent"
        ? "bg-emerald-500/15 text-emerald-300 border border-emerald-500/40"
        : report.label === "Good"
        ? "bg-amber-500/15 text-amber-200 border border-amber-500/40"
        : "bg-rose-500/15 text-rose-200 border border-rose-500/40";
    return (
      <span className={`${base} ${color}`}>
        <span className="h-1.5 w-1.5 rounded-full bg-current" />
        <span>{report.label}</span>
        <span className="opacity-70">({Math.round(report.confidence * 100)}%)</span>
      </span>
    );
  };

  return (
    <div className="space-y-4">
      <div className="glass-card px-5 py-4">
        <div className="flex flex-wrap items-end justify-between gap-3">
          <div>
            <h1 className="text-sm font-semibold text-slate-50">Browse equipment</h1>
            <p className="mt-1 text-xs text-slate-400">
              Filter by use-case and location. All items show AI health and certificate status.
            </p>
          </div>
          <div className="flex flex-wrap gap-2 text-xs">
            <button
              type="button"
              onClick={loadListings}
              className="rounded-full border border-slate-700/70 bg-slate-900/60 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-slate-800/80"
            >
              Refresh
            </button>
            <Link to="/listings/new" className="btn-primary px-3 py-1.5">
              Create listing
            </Link>
          </div>
        </div>

        <div className="mt-4 grid gap-3 md:grid-cols-[2fr,1.5fr]">
          <div className="space-y-2 text-xs">
            <label className="block text-[11px] font-medium text-slate-300">Location</label>
            <input
              className="input"
              placeholder="e.g. Bangalore, 560001"
              value={location}
              onChange={(e) => setLocation(e.target.value)}
            />
          </div>
          <div className="space-y-2 text-xs">
            <label className="block text-[11px] font-medium text-slate-300">Use-case template</label>
            <select
              className="input"
              value={category}
              onChange={(e) => setCategory(e.target.value)}
            >
              <option value="">All categories</option>
              <option value="construction">Construction & contractor gear</option>
              <option value="events">Events & staging</option>
              <option value="tools">Tools & DIY</option>
              <option value="other">Other equipment</option>
            </select>
          </div>
        </div>
      </div>

      <div className="grid gap-3 md:grid-cols-2">
        {loading && (
          <div className="glass-card px-5 py-4 text-xs text-slate-300">Loading listings...</div>
        )}
        {!loading && items.length === 0 && (
          <div className="glass-card px-5 py-4 text-xs text-slate-300">
            No listings match your filters yet. Try adjusting your search or create the first one.
          </div>
        )}
        {items.map((listing) => (
          <Link
            key={listing.id}
            to={`/listings/${listing.id}`}
            className="glass-card flex flex-col justify-between px-5 py-4 hover:shadow-eqx-accent/30 hover:border-eqx-accent-soft/40 transition-shadow"
          >
            <div className="space-y-2">
              <div className="flex items-start justify-between gap-2">
                <div>
                  <h2 className="text-sm font-semibold text-slate-50 line-clamp-2">
                    {listing.title}
                  </h2>
                  <p className="mt-1 text-[11px] text-slate-400 line-clamp-2">
                    {listing.description}
                  </p>
                </div>
                <div className="text-right text-xs font-semibold text-slate-50">
                  <div>
                    ₹{listing.price_per_day}
                    <span className="text-[11px] text-slate-400"> /day</span>
                  </div>
                  <div className="mt-0.5 text-[11px] text-slate-400">
                    {categoryLabels[listing.category] ?? "Other"}
                  </div>
                </div>
              </div>

              <div className="mt-1 flex flex-wrap items-center gap-2 text-[11px] text-slate-400">
                <span>{listing.location_text}</span>
                <span className="text-slate-600">•</span>
                <span className="capitalize">{listing.pickup_type.replace("_", " ")}</span>
              </div>
            </div>

            <div className="mt-3 flex flex-wrap items-center justify-between gap-2 text-[11px]">
              <div className="flex flex-wrap items-center gap-2">
                {healthBadge(listing)}
                {listing.blockchain_hash && (
                  <span className="inline-flex items-center gap-1 rounded-full bg-slate-900/80 px-2 py-0.5 text-[10px] text-slate-300">
                    <span className="h-1.5 w-1.5 rounded-full bg-sky-400" />
                    Certified on local ledger
                  </span>
                )}
              </div>
              <span className="text-slate-400">Tap to see impact & book →</span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
};
