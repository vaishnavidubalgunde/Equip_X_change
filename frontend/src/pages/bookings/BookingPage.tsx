import { FormEvent, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import { apiClient } from "../../utils/apiClient";

interface BookingResponse {
  id: number;
  stripe_client_secret: string;
}

export const BookingPage = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!id) return;
    setError(null);
    setLoading(true);
    try {
      const res = await apiClient.post<BookingResponse>("/api/bookings/", {
        listing: Number(id),
        start_date: startDate,
        end_date: endDate,
      });
      // For now we don&apos;t integrate the full Stripe.js flow; we just show success.
      navigate("/dashboard");
      console.log("PaymentIntent client_secret", res.data.stripe_client_secret);
    } catch (err) {
      setError("Unable to create booking. Please check your dates and try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-card max-w-lg px-5 py-4">
      <h1 className="text-sm font-semibold text-slate-50">Book this listing</h1>
      <p className="mt-1 text-xs text-slate-400">
        Select your rental window. Payment will be authorised securely once you confirm.
      </p>

      <form onSubmit={handleSubmit} className="mt-4 space-y-3 text-xs">
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
          <div className="space-y-1">
            <label className="block text-[11px] font-medium text-slate-300">Start date</label>
            <input
              type="date"
              className="input"
              value={startDate}
              onChange={(e) => setStartDate(e.target.value)}
              required
            />
          </div>
          <div className="space-y-1">
            <label className="block text-[11px] font-medium text-slate-300">End date</label>
            <input
              type="date"
              className="input"
              value={endDate}
              onChange={(e) => setEndDate(e.target.value)}
              required
            />
          </div>
        </div>

        {error && (
          <div className="rounded-lg border border-red-500/40 bg-red-500/10 px-3 py-2 text-[11px] text-red-200">
            {error}
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          className="btn-primary mt-1 w-full justify-center py-2 text-sm disabled:opacity-60"
        >
          {loading ? "Creating booking..." : "Confirm booking & continue"}
        </button>
      </form>
    </div>
  );
};
