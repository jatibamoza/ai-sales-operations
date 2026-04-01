import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Layout } from './components/Layout/Layout';
import { Dashboard } from './pages/Dashboard';
import { LeadDetailPage } from './pages/LeadDetailPage';
import { ListingsPage } from './pages/ListingsPage';
import { AgentsPage } from './pages/AgentsPage';
import { SyncHistoryPage } from './pages/SyncHistoryPage';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="leads/:id" element={<LeadDetailPage />} />
          <Route path="listings" element={<ListingsPage />} />
          <Route path="agents" element={<AgentsPage />} />
          <Route path="sync" element={<SyncHistoryPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
