import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft, Play, Brain, Building2, UserCheck, Info, AlertTriangle, Lightbulb, Target } from 'lucide-react';
import { fetchLead } from '../api/leads';
import { getProcessingResults } from '../api/processing';
import { fetchSyncHistoryForLead } from '../api/sync';
import { useProcessing } from '../hooks/useProcessing';
import type { Lead } from '../types/lead';
import type { ProcessingResult } from '../types/ai-results';
import type { SyncHistoryEntry } from '../types/sync';
import { PriorityBadge } from '../components/badges/PriorityBadge';
import { FlagBadge } from '../components/badges/FlagBadge';
import { StatusBadge } from '../components/badges/StatusBadge';
import { MatchScoreBar } from '../components/shared/MatchScoreBar';
import { LoadingSpinner } from '../components/shared/LoadingSpinner';
import { contactName, formatDateTime } from '../utils/formatters';

export function LeadDetailPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [lead, setLead] = useState<Lead | null>(null);
  const [result, setResult] = useState<ProcessingResult | null>(null);
  const [syncEntries, setSyncEntries] = useState<SyncHistoryEntry[]>([]);
  const [loading, setLoading] = useState(true);

  const loadData = async () => {
    if (!id) return;
    setLoading(true);
    try {
      const l = await fetchLead(id);
      setLead(l);
      try {
        const r = await getProcessingResults(id);
        setResult(r);
      } catch { /* not yet processed */ }
      try {
        const s = await fetchSyncHistoryForLead(id);
        setSyncEntries(s);
      } catch { /* no sync history */ }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadData(); }, [id]);

  const { processing, runProcessLead } = useProcessing(loadData);

  if (loading) return <LoadingSpinner message="Loading lead details..." />;
  if (!lead) return <div className="text-center py-8 text-gray-500">Lead not found.</div>;

  const intel = result?.intelligence;
  const matches = result?.matches || [];
  const routing = result?.routing;

  return (
    <div>
      <button onClick={() => navigate('/')} className="flex items-center gap-1 text-sm text-gray-500 hover:text-gray-700 mb-4">
        <ArrowLeft className="w-4 h-4" /> Back to Dashboard
      </button>

      {/* Header */}
      <div className="flex items-start justify-between mb-6">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">{lead.Company}</h1>
          <p className="text-gray-600">{contactName(lead.FirstName, lead.LastName)} &middot; {lead.Email}</p>
        </div>
        <button
          onClick={() => id && runProcessLead(id)}
          disabled={processing}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 transition-colors"
        >
          <Play className="w-4 h-4" />
          {processing ? 'Processing...' : 'Process Lead'}
        </button>
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Left column: Lead info */}
        <div className="col-span-2 space-y-6">
          {/* Lead info card */}
          <div className="bg-white rounded-lg border p-5">
            <h2 className="flex items-center gap-2 text-lg font-semibold mb-3"><Info className="w-5 h-5 text-blue-600" /> Lead Information</h2>
            <div className="grid grid-cols-2 gap-3 text-sm">
              <div><span className="text-gray-500">Phone:</span> {lead.Phone || 'N/A'}</div>
              <div><span className="text-gray-500">Industry:</span> {lead.Industry || 'N/A'}</div>
              <div><span className="text-gray-500">Source:</span> {lead.LeadSource}</div>
              <div><span className="text-gray-500">Employees:</span> {lead.NumberOfEmployees || 'N/A'}</div>
              <div><span className="text-gray-500">Status:</span> <StatusBadge status={lead.Status} /></div>
              <div><span className="text-gray-500">Rating:</span> <PriorityBadge priority={lead.Rating} /></div>
            </div>
            <div className="mt-3 text-sm">
              <span className="text-gray-500">Description:</span>
              <p className="mt-1 text-gray-700 bg-gray-50 p-3 rounded">{lead.Description}</p>
            </div>
            {lead.Custom_Notes__c && (
              <div className="mt-3 text-sm">
                <span className="text-gray-500">Notes:</span>
                <p className="mt-1 text-gray-600">{lead.Custom_Notes__c}</p>
              </div>
            )}
          </div>

          {/* Intelligence */}
          {intel && (
            <div className="bg-white rounded-lg border p-5">
              <h2 className="flex items-center gap-2 text-lg font-semibold mb-3"><Brain className="w-5 h-5 text-purple-600" /> AI Intelligence</h2>
              <div className="flex items-center gap-3 mb-3">
                <PriorityBadge priority={intel.priority} />
                <span className="text-sm text-gray-600">{intel.priority_reasoning}</span>
              </div>
              <div className="grid grid-cols-2 gap-3 text-sm mb-3">
                <div><span className="text-gray-500">Urgency:</span> <span className="font-medium">{intel.urgency}</span></div>
                <div><span className="text-gray-500">Budget:</span> <span className="font-medium">{intel.budget_estimate || 'Unknown'}</span></div>
              </div>
              {intel.flags.length > 0 && (
                <div className="flex gap-2 flex-wrap mb-3">
                  {intel.flags.map(flag => <FlagBadge key={flag} flag={flag} />)}
                </div>
              )}
              {intel.insights.length > 0 && (
                <div className="mb-3">
                  <h3 className="flex items-center gap-1 text-sm font-medium text-gray-700 mb-1"><Lightbulb className="w-4 h-4" /> Insights</h3>
                  <ul className="list-disc list-inside text-sm text-gray-600 space-y-1">
                    {intel.insights.map((insight, i) => <li key={i}>{insight}</li>)}
                  </ul>
                </div>
              )}
              {intel.recommended_actions.length > 0 && (
                <div className="mb-3">
                  <h3 className="flex items-center gap-1 text-sm font-medium text-gray-700 mb-1"><Target className="w-4 h-4" /> Recommended Actions</h3>
                  <ul className="list-disc list-inside text-sm text-gray-600 space-y-1">
                    {intel.recommended_actions.map((action, i) => <li key={i}>{action}</li>)}
                  </ul>
                </div>
              )}
              {intel.cross_references.length > 0 && (
                <div>
                  <h3 className="text-sm font-medium text-gray-700 mb-1">Cross-References</h3>
                  <ul className="list-disc list-inside text-sm text-gray-600 space-y-1">
                    {intel.cross_references.map((ref, i) => <li key={i}>{ref}</li>)}
                  </ul>
                </div>
              )}
            </div>
          )}

          {/* Matched Listings */}
          {matches.length > 0 && (
            <div className="bg-white rounded-lg border p-5">
              <h2 className="flex items-center gap-2 text-lg font-semibold mb-3"><Building2 className="w-5 h-5 text-green-600" /> Matched Listings</h2>
              <div className="space-y-4">
                {matches.map(match => (
                  <div key={match.listing_id} className="border rounded-lg p-4">
                    <div className="flex items-center justify-between mb-2">
                      <h3 className="font-medium text-gray-900">{match.listing_name}</h3>
                      <span className="text-xs text-gray-500">{match.listing_id}</span>
                    </div>
                    <MatchScoreBar score={match.score} />
                    <p className="mt-2 text-sm text-gray-600">{match.reasoning}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Right column */}
        <div className="space-y-6">
          {/* Routing */}
          {routing && (
            <div className="bg-white rounded-lg border p-5">
              <h2 className="flex items-center gap-2 text-lg font-semibold mb-3"><UserCheck className="w-5 h-5 text-blue-600" /> Assigned Agent</h2>
              <p className="text-lg font-medium text-gray-900">{routing.agent_name}</p>
              <div className="flex items-center gap-2 mt-1 mb-3">
                <span className="text-sm text-gray-500">Confidence:</span>
                <span className="text-sm font-medium">{Math.round(routing.confidence * 100)}%</span>
              </div>
              <p className="text-sm text-gray-600">{routing.reasoning}</p>
            </div>
          )}

          {/* Processing status */}
          <div className="bg-white rounded-lg border p-5">
            <h2 className="text-lg font-semibold mb-3">Processing Status</h2>
            <StatusBadge status={result?.status || 'pending'} />
            {result?.processed_at && (
              <p className="text-xs text-gray-400 mt-2">Processed: {formatDateTime(result.processed_at)}</p>
            )}
            {result?.error && (
              <div className="mt-2 p-2 bg-red-50 rounded text-sm text-red-700">
                <AlertTriangle className="w-4 h-4 inline mr-1" />{result.error}
              </div>
            )}
          </div>

          {/* Sync History */}
          {syncEntries.length > 0 && (
            <div className="bg-white rounded-lg border p-5">
              <h2 className="text-lg font-semibold mb-3">Sync History</h2>
              <div className="space-y-2">
                {syncEntries.map(entry => (
                  <div key={entry.id} className="text-xs border-l-2 border-blue-300 pl-2">
                    <span className={`font-medium ${entry.operation === 'CREATE' ? 'text-green-700' : 'text-blue-700'}`}>
                      {entry.operation}
                    </span>{' '}
                    {entry.object_type} <span className="text-gray-400">{formatDateTime(entry.timestamp)}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {!result && (
            <div className="bg-blue-50 rounded-lg border border-blue-200 p-5 text-center">
              <Brain className="w-8 h-8 text-blue-400 mx-auto mb-2" />
              <p className="text-sm text-blue-700">This lead hasn't been processed yet. Click "Process Lead" to run AI analysis.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
