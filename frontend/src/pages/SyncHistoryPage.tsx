import { useState } from 'react';
import { History } from 'lucide-react';
import { useSyncHistory } from '../hooks/useSyncHistory';
import { LoadingSpinner } from '../components/shared/LoadingSpinner';
import { formatDateTime } from '../utils/formatters';

export function SyncHistoryPage() {
  const { entries, loading, error, refresh } = useSyncHistory();
  const [leadFilter, setLeadFilter] = useState('');

  if (loading) return <LoadingSpinner message="Loading sync history..." />;
  if (error) return <div className="text-red-600 py-8 text-center">{error}</div>;

  const filtered = leadFilter
    ? entries.filter(e => e.lead_id.includes(leadFilter))
    : entries;

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Sync History</h1>
        <div className="flex gap-2">
          <input
            type="text"
            placeholder="Filter by Lead ID..."
            value={leadFilter}
            onChange={e => setLeadFilter(e.target.value)}
            className="px-3 py-1.5 border rounded-md text-sm w-48"
          />
          <button onClick={refresh} className="px-3 py-1.5 border rounded-md text-sm hover:bg-gray-50">
            Refresh
          </button>
        </div>
      </div>

      {entries.length === 0 ? (
        <div className="bg-white rounded-lg border p-12 text-center">
          <History className="w-10 h-10 text-gray-300 mx-auto mb-3" />
          <p className="text-gray-500">No sync operations yet. Process leads to see sync activity.</p>
        </div>
      ) : (
        <div className="bg-white rounded-lg border overflow-hidden">
          <table className="w-full text-sm">
            <thead className="bg-gray-50 border-b">
              <tr>
                <th className="text-left px-4 py-3 font-medium text-gray-600">Timestamp</th>
                <th className="text-left px-4 py-3 font-medium text-gray-600">Operation</th>
                <th className="text-left px-4 py-3 font-medium text-gray-600">Object</th>
                <th className="text-left px-4 py-3 font-medium text-gray-600">Record ID</th>
                <th className="text-left px-4 py-3 font-medium text-gray-600">Lead ID</th>
                <th className="text-left px-4 py-3 font-medium text-gray-600">Fields</th>
              </tr>
            </thead>
            <tbody className="divide-y">
              {filtered.map(entry => (
                <tr key={entry.id} className="hover:bg-gray-50">
                  <td className="px-4 py-3 text-gray-600">{formatDateTime(entry.timestamp)}</td>
                  <td className="px-4 py-3">
                    <span className={`px-2 py-0.5 rounded text-xs font-medium ${
                      entry.operation === 'CREATE' ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'
                    }`}>
                      {entry.operation}
                    </span>
                  </td>
                  <td className="px-4 py-3 text-gray-700">{entry.object_type}</td>
                  <td className="px-4 py-3 text-gray-500 font-mono text-xs">{entry.record_id}</td>
                  <td className="px-4 py-3 text-gray-500 font-mono text-xs">{entry.lead_id}</td>
                  <td className="px-4 py-3 text-gray-500 text-xs">
                    {Object.keys(entry.fields_changed).join(', ')}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {filtered.length === 0 && (
            <div className="text-center py-6 text-gray-400">No entries match the filter.</div>
          )}
        </div>
      )}
    </div>
  );
}
