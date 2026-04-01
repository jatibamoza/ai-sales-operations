import { useState, useEffect, useCallback } from 'react';
import type { Lead, Account, Opportunity } from '../types/lead';
import type { Agent } from '../types/agent';
import type { ProcessingStatus } from '../types/ai-results';
import { fetchLeads, fetchAccounts, fetchOpportunities, fetchUsers } from '../api/leads';
import { getProcessingStatus } from '../api/processing';

export function useLeads() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [accounts, setAccounts] = useState<Account[]>([]);
  const [opportunities, setOpportunities] = useState<Opportunity[]>([]);
  const [agents, setAgents] = useState<Agent[]>([]);
  const [status, setStatus] = useState<ProcessingStatus>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const [l, a, o, u, s] = await Promise.all([
        fetchLeads(),
        fetchAccounts(),
        fetchOpportunities(),
        fetchUsers(),
        getProcessingStatus(),
      ]);
      setLeads(l);
      setAccounts(a);
      setOpportunities(o);
      setAgents(u);
      setStatus(s);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to load data');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { load(); }, [load]);

  return { leads, accounts, opportunities, agents, status, loading, error, refresh: load };
}
