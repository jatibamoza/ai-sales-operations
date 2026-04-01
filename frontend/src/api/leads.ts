import client from './client';
import type { Lead, Account, Opportunity } from '../types/lead';
import type { Agent } from '../types/agent';

interface SFListResponse<T> {
  totalSize: number;
  done: boolean;
  records: T[];
}

export async function fetchLeads(): Promise<Lead[]> {
  const { data } = await client.get<SFListResponse<Lead>>('/services/data/v59.0/sobjects/Lead/');
  return data.records;
}

export async function fetchLead(id: string): Promise<Lead> {
  const { data } = await client.get<Lead>(`/services/data/v59.0/sobjects/Lead/${id}`);
  return data;
}

export async function fetchAccounts(): Promise<Account[]> {
  const { data } = await client.get<SFListResponse<Account>>('/services/data/v59.0/sobjects/Account/');
  return data.records;
}

export async function fetchOpportunities(): Promise<Opportunity[]> {
  const { data } = await client.get<SFListResponse<Opportunity>>('/services/data/v59.0/sobjects/Opportunity/');
  return data.records;
}

export async function fetchUsers(): Promise<Agent[]> {
  const { data } = await client.get<SFListResponse<Agent>>('/services/data/v59.0/sobjects/User/');
  return data.records;
}
