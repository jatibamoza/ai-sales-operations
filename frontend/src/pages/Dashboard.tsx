import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Play, TrendingUp, AlertTriangle, Clock, Users } from 'lucide-react';
import { useLeads } from '../hooks/useLeads';
import { useProcessing } from '../hooks/useProcessing';
import { PriorityBadge } from '../components/badges/PriorityBadge';
import { StatusBadge } from '../components/badges/StatusBadge';
import { LoadingSpinner } from '../components/shared/LoadingSpinner';
import { contactName } from '../utils/formatters';

export function Dashboard() {
  const { leads, agents, status, loading, error, refresh } = useLeads();
  const { processing, error: processError, runProcessAll } = useProcessing(refresh);
  const navigate = useNavigate();

  const [priorityFilter, setPriorityFilter] = useState('All');
  const [statusFilter, setStatusFilter] = useState('All');

  if (loading) return <LoadingSpinner message="Loading dashboard..." />;
  if (error) return <div className="text-red-600 py-8 text-center">{error}</div>;

  const hotCount = leads.filter(l => l.Rating === 'Hot').length;
  const warmCount = leads.filter(l => l.Rating === 'Warm').length;
  const processedCount = Object.values(status).filter(s => s === 'completed').length;
  const activeAgents = agents.filter(a => a.IsActive).length;

  const filtered = leads.filter(l => {
    if (priorityFilter !== 'All' && l.Rating !== priorityFilter) return false;
    if (statusFilter !== 'All' && l.Status !== statusFilter) return false;
    return true;
  });

  const agentMap = Object.fromEntries(agents.map(a => [a.Id, a.Name]));

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <button
          onClick={runProcessAll}
          disabled={processing}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        >
          <Play className="w-4 h-4" />
          {processing ? 'Processing...' : 'Process All Leads'}
        </button>
      </div>

      {/* Summary cards */}
      <div className="grid grid-cols-4 gap-4 mb-6">
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-2 text-gray-500 text-sm mb-1">
            <TrendingUp className="w-4 h-4" />
            Total Leads
          </div>
          <p className="text-2xl font-bold">{leads.length}</p>
        </div>
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-2 text-gray-500 text-sm mb-1">
            <Clock className="w-4 h-4" />
            Processed
          </div>
          <p className="text-2xl font-bold">{processedCount} <span className="text-sm text-gray-400">/ {leads.length}</span></p>
        </div>
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-2 text-gray-500 text-sm mb-1">
            <AlertTriangle className="w-4 h-4" />
            Hot Leads
          </div>
          <p className="text-2xl font-bold text-red-600">{hotCount} <span className="text-orange-500 text-lg">+{warmCount} warm</span></p>
        </div>
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-2 text-gray-500 text-sm mb-1">
            <Users className="w-4 h-4" />
            Active Agents
          </div>
          <p className="text-2xl font-bold">{activeAgents}</p>
        </div>
      </div>

      {/* Processing feedback */}
      {processError && (
        <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg text-sm text-red-700">
          <AlertTriangle className="w-4 h-4 inline mr-1" />
          Processing error: {processError}
        </div>
      )}
      {processing && (
        <div className="mb-4 p-3 bg-blue-50 border border-blue-200 rounded-lg text-sm text-blue-700">
          <Clock className="w-4 h-4 inline mr-1 animate-spin" />
          Processing all leads with AI... This may take a few minutes.
        </div>
      )}

      {/* Filters */}
      <div className="flex gap-3 mb-4">
        <select
          value={priorityFilter}
          onChange={e => setPriorityFilter(e.target.value)}
          className="px-3 py-1.5 border rounded-md text-sm bg-white"
        >
          <option value="All">All Priorities</option>
          <option value="Hot">Hot</option>
          <option value="Warm">Warm</option>
          <option value="Cold">Cold</option>
        </select>
        <select
          value={statusFilter}
          onChange={e => setStatusFilter(e.target.value)}
          className="px-3 py-1.5 border rounded-md text-sm bg-white"
        >
          <option value="All">All Statuses</option>
          <option value="New">New</option>
          <option value="Working">Working</option>
        </select>
      </div>

      {/* Lead table */}
      <div className="bg-white rounded-lg border overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-gray-50 border-b">
            <tr>
              <th className="text-left px-4 py-3 font-medium text-gray-600">Company</th>
              <th className="text-left px-4 py-3 font-medium text-gray-600">Contact</th>
              <th className="text-left px-4 py-3 font-medium text-gray-600">Industry</th>
              <th className="text-left px-4 py-3 font-medium text-gray-600">Priority</th>
              <th className="text-left px-4 py-3 font-medium text-gray-600">Status</th>
              <th className="text-left px-4 py-3 font-medium text-gray-600">AI Status</th>
              <th className="text-left px-4 py-3 font-medium text-gray-600">Agent</th>
            </tr>
          </thead>
          <tbody className="divide-y">
            {filtered.map(lead => (
              <tr
                key={lead.Id}
                onClick={() => navigate(`/leads/${lead.Id}`)}
                className="hover:bg-blue-50 cursor-pointer transition-colors"
              >
                <td className="px-4 py-3 font-medium text-gray-900">{lead.Company}</td>
                <td className="px-4 py-3 text-gray-600">{contactName(lead.FirstName, lead.LastName)}</td>
                <td className="px-4 py-3 text-gray-600">{lead.Industry || '-'}</td>
                <td className="px-4 py-3"><PriorityBadge priority={lead.Rating} /></td>
                <td className="px-4 py-3"><StatusBadge status={lead.Status} /></td>
                <td className="px-4 py-3"><StatusBadge status={status[lead.Id] || 'pending'} /></td>
                <td className="px-4 py-3 text-gray-600">{lead.OwnerId ? agentMap[lead.OwnerId] || '-' : '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {filtered.length === 0 && (
          <div className="text-center py-8 text-gray-500">No leads match the selected filters.</div>
        )}
      </div>
    </div>
  );
}
