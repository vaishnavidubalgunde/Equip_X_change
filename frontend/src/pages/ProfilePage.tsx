import { useAuth } from "../state/AuthContext";

export const ProfilePage = () => {
  const { user } = useAuth();

  if (!user) return null;

  return (
    <div className="glass-card max-w-xl px-5 py-4 text-xs text-slate-300">
      <h1 className="text-sm font-semibold text-slate-50">Profile & verification</h1>
      <p className="mt-1 text-xs text-slate-400">
        Basic details for now. In later iterations this will hold KYC checks and payout settings.
      </p>

      <dl className="mt-4 grid grid-cols-1 gap-3 sm:grid-cols-2">
        <div>
          <dt className="text-[11px] font-medium text-slate-400">Username</dt>
          <dd className="mt-1 text-sm text-slate-100">{user.username}</dd>
        </div>
        <div>
          <dt className="text-[11px] font-medium text-slate-400">Email</dt>
          <dd className="mt-1 text-sm text-slate-100">{user.email}</dd>
        </div>
        <div>
          <dt className="text-[11px] font-medium text-slate-400">Phone</dt>
          <dd className="mt-1 text-sm text-slate-100">{user.phone || "Not provided"}</dd>
        </div>
        <div>
          <dt className="text-[11px] font-medium text-slate-400">Role</dt>
          <dd className="mt-1 text-sm capitalize text-slate-100">{user.role}</dd>
        </div>
        <div>
          <dt className="text-[11px] font-medium text-slate-400">Verification</dt>
          <dd className="mt-1 text-sm text-emerald-300">
            {user.is_verified ? "Verified" : "Pending"}
          </dd>
        </div>
        <div>
          <dt className="text-[11px] font-medium text-slate-400">Average rating</dt>
          <dd className="mt-1 text-sm text-slate-100">{user.rating.toFixed(1)} / 5.0</dd>
        </div>
      </dl>
    </div>
  );
};
