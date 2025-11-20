import { Navigate, Route, Routes } from "react-router-dom";

import { ProtectedRoute } from "./routes/ProtectedRoute";
import { DashboardPage } from "./pages/DashboardPage";
import { LoginPage } from "./pages/auth/LoginPage";
import { SignupPage } from "./pages/auth/SignupPage";
import { ListingsPage } from "./pages/listings/ListingsPage";
import { ListingDetailPage } from "./pages/listings/ListingDetailPage";
import { ListingCreatePage } from "./pages/listings/ListingCreatePage";
import { BookingPage } from "./pages/bookings/BookingPage";
import { ProfilePage } from "./pages/ProfilePage";
import { Shell } from "./components/layout/Shell";

export const App = () => {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/signup" element={<SignupPage />} />

      <Route
        path="/"
        element={
          <ProtectedRoute>
            <Shell />
          </ProtectedRoute>
        }
      >
        <Route index element={<DashboardPage />} />
        <Route path="dashboard" element={<DashboardPage />} />
        <Route path="listings" element={<ListingsPage />} />
        <Route path="listings/new" element={<ListingCreatePage />} />
        <Route path="listings/:id" element={<ListingDetailPage />} />
        <Route path="bookings/:id" element={<BookingPage />} />
        <Route path="profile" element={<ProfilePage />} />
      </Route>

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
};
