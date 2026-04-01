import { useState, useEffect, useCallback } from 'react';
import type { SyncHistoryEntry } from '../types/sync';
import { fetchSyncHistory } from '../api/sync';

export function useSyncHistory() {
  const [entries, setEntries] = useState<SyncHistoryEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      setLoading(true);
      const data = await fetchSyncHistory();
      setEntries(data);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to load sync history');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { load(); }, [load]);

  return { entries, loading, error, refresh: load };
}
