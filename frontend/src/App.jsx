import { Routes, Route } from "react-router-dom";
import DashboardPage from "./pages/DashboardPage";
import TargetDetailPage from "./pages/TargetDetailPage";

function App() {
  return (
    <Routes>
      <Route path="/" element={<DashboardPage />} />
      <Route path="/targets/:id" element={<TargetDetailPage />} />
    </Routes>
  );
}

export default App;