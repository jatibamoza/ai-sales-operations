import client from './client';
import type { SyncHistoryEntry } from '../types/sync';

export async function fetchSyncHistory(): Promise<SyncHistoryEntry[]> {
  const { data } = await client.get<SyncHistoryEntry[]>('/api/sync-history/');
  return data;
}

export async function fetchSyncHistoryForLead(leadId: string): Promise<SyncHistoryEntry[]> {
  const { data } = await client.get<SyncHistoryEntry[]>(`/api/sync-history/${leadId}`);
  return data;
}
