import { useLeads } from '../hooks/useLeads';
import { LoadingSpinner } from '../components/shared/LoadingSpinner';
import { UserCheck, UserX, Briefcase } from 'lucide-react';
import { contactName } from '../utils/formatters';

export function AgentsPage() {
  const { leads, agents, loading, error } = useLeads();

  if (loading) return <LoadingSpinner message="Loading agents..." />;
  if (error) return <div className="text-red-600 py-8 text-center">{error}</div>;

  const agentLeads: Record<string, typeof leads> = {};
  for (const agent of agents) {
    agentLeads[agent.Id] = leads.filter(l => l.OwnerId === agent.Id);
  }

  const maxLeads = Math.max(...Object.values(agentLeads).map(l => l.length), 1);

  return (
    <div>
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Agent Workload</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {agents.map(agent => {
          const assigned = agentLeads[agent.Id] || [];
          const barWidth = maxLeads > 0 ? (assigned.length / maxLeads) * 100 : 0;

          return (
            <div
              key={agent.Id}
              className={`bg-white rounded-lg border p-5 ${!agent.IsActive ? 'opacity-50' : ''}`}
            >
              <div className="flex items-center justify-between mb-2">
                <div className="flex items-center gap-2">
                  {agent.IsActive ? (
                    <UserCheck className="w-5 h-5 text-green-600" />
                  ) : (
                    <UserX className="w-5 h-5 text-red-400" />
                  )}
                  <div>
                    <h3 className="font-semibold text-gray-900">{agent.Name}</h3>
                    <p className="text-xs text-gray-500">{agent.Role}</p>
                  </div>
                </div>
                {!agent.IsActive && (
                  <span className="text-xs bg-red-100 text-red-700 px-2 py-0.5 rounded">Inactive</span>
                )}
              </div>

              {agent.Speciality__c && (
                <div className="flex items-center gap-1 text-sm text-gray-600 mb-3">
                  <Briefcase className="w-3.5 h-3.5" /> {agent.Speciality__c}
                </div>
              )}

              {/* Workload bar */}
              <div className="mb-3">
                <div className="flex items-center justify-between text-xs text-gray-500 mb-1">
                  <span>Assigned Leads</span>
                  <span className="font-medium text-gray-700">{assigned.length}</span>
                </div>
                <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-blue-500 rounded-full transition-all"
                    style={{ width: `${barWidth}%` }}
                  />
                </div>
              </div>

              {/* Lead list */}
              {assigned.length > 0 ? (
                <ul className="space-y-1">
                  {assigned.map(lead => (
                    <li key={lead.Id} className="text-sm text-gray-600 flex items-center gap-1">
                      <span className="w-1.5 h-1.5 rounded-full bg-blue-400 inline-block" />
                      {lead.Company} — {contactName(lead.FirstName, lead.LastName)}
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm text-gray-400 italic">
                  {agent.IsActive ? 'No leads assigned' : 'Inactive — not receiving leads'}
                </p>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
