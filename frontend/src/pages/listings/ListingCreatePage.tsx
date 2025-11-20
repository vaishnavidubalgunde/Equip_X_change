import { FormEvent, useState } from "react";

import { apiClient } from "../../utils/apiClient";

interface PredictResponse {
  label: string;
  confidence: number;
  suggestions: string[];
}

export const ListingCreatePage = () => {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState("tools");
  const [pricePerDay, setPricePerDay] = useState("500");
  const [location, setLocation] = useState("");
  const [pickupType, setPickupType] = useState("hub_pickup");
  const [images, setImages] = useState<FileList | null>(null);
  const [creating, setCreating] = useState(false);
  const [aiResult, setAiResult] = useState<PredictResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    setAiResult(null);
    setCreating(true);
    try {
      const res = await apiClient.post("/api/listings/", {
        title,
        description,
        category,
        price_per_day: pricePerDay,
        location_text: location,
        pickup_type: pickupType,
      });
      const listingId = res.data.id as number;

      if (images && images.length > 0) {
        const file = images[0];
        const formData = new FormData();
        formData.append("image", file);
        await apiClient.post(`/api/listings/${listingId}/upload-image/`, formData, {
          headers: { "Content-Type": "multipart/form-data" },
        });
      }

      const predictRes = await apiClient.post<PredictResponse>("/api/ai/predict/", {
        listing_id: listingId,
      });
      setAiResult(predictRes.data);
    } catch (err) {
      setError("Unable to create listing. Please check your inputs and try again.");
    } finally {
      setCreating(false);
    }
  };

  return (
    <div className="space-y-4">
      <div className="glass-card px-5 py-4">
        <h1 className="text-sm font-semibold text-slate-50">Create a new listing</h1>
        <p className="mt-1 text-xs text-slate-400">
          Upload clear photos, describe the use-case, and we&apos;ll run an AI condition check for
          renters.
        </p>

        <form onSubmit={handleSubmit} className="mt-4 grid gap-3 md:grid-cols-[2fr,1.4fr]">
          <div className="space-y-3 text-xs">
            <div className="space-y-1">
              <label className="block text-[11px] font-medium text-slate-300">Title</label>
              <input
                className="input"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                required
              />
            </div>
            <div className="space-y-1">
              <label className="block text-[11px] font-medium text-slate-300">Description</label>
              <textarea
                className="input min-h-[96px] resize-y"
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                required
              />
            </div>
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
              <div className="space-y-1">
                <label className="block text-[11px] font-medium text-slate-300">Category</label>
                <select
                  className="input"
                  value={category}
                  onChange={(e) => setCategory(e.target.value)}
                >
                  <option value="construction">Construction</option>
                  <option value="events">Events</option>
                  <option value="tools">Tools & DIY</option>
                  <option value="other">Other</option>
                </select>
              </div>
              <div className="space-y-1">
                <label className="block text-[11px] font-medium text-slate-300">Price per day</label>
                <input
                  className="input"
                  type="number"
                  min={0}
                  value={pricePerDay}
                  onChange={(e) => setPricePerDay(e.target.value)}
                  required
                />
              </div>
              <div className="space-y-1">
                <label className="block text-[11px] font-medium text-slate-300">Pickup type</label>
                <select
                  className="input"
                  value={pickupType}
                  onChange={(e) => setPickupType(e.target.value)}
                >
                  <option value="hub_pickup">Micro-hub pickup</option>
                  <option value="home_delivery">Home delivery</option>
                </select>
              </div>
            </div>
            <div className="space-y-1">
              <label className="block text-[11px] font-medium text-slate-300">Location</label>
              <input
                className="input"
                placeholder="Area, city or pincode"
                value={location}
                onChange={(e) => setLocation(e.target.value)}
                required
              />
            </div>
          </div>

          <div className="space-y-3 text-xs">
            <div className="space-y-1">
              <label className="block text-[11px] font-medium text-slate-300">
                Upload photos
              </label>
              <input
                type="file"
                accept="image/*"
                onChange={(e) => setImages(e.target.files)}
                className="text-[11px] text-slate-300 file:mr-3 file:rounded-full file:border-0 file:bg-slate-800 file:px-3 file:py-1 file:text-xs file:font-medium file:text-slate-100 hover:file:bg-slate-700"
              />
              <p className="mt-1 text-[11px] text-slate-500">
                Max 5MB, clear lighting, front & side angles. GPS data is stripped on upload.
              </p>
            </div>

            {error && (
              <div className="rounded-lg border border-red-500/40 bg-red-500/10 px-3 py-2 text-[11px] text-red-200">
                {error}
              </div>
            )}

            <button
              type="submit"
              disabled={creating}
              className="btn-primary mt-2 w-full justify-center py-2 text-sm disabled:opacity-60"
            >
              {creating ? "Creating & analysing..." : "Create listing & run AI check"}
            </button>

            {aiResult && (
              <div className="mt-3 rounded-xl bg-slate-900/70 px-3 py-3 text-[11px] text-slate-200">
                <div className="mb-1 flex items-center justify-between">
                  <span className="font-semibold">AI condition rating</span>
                  <span className="rounded-full bg-emerald-500/10 px-2 py-0.5 text-xs text-emerald-300">
                    {aiResult.label} ({Math.round(aiResult.confidence * 100)}%)
                  </span>
                </div>
                <ul className="mt-1 list-disc space-y-1 pl-4 text-slate-400">
                  {aiResult.suggestions.map((s) => (
                    <li key={s}>{s}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        </form>
      </div>
    </div>
  );
};
