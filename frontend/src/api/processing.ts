import client from './client';
import type { ProcessingResult, ProcessAllResponse, ProcessingStatus } from '../types/ai-results';

export async function processLead(leadId: string): Promise<ProcessingResult> {
  const { data } = await client.post<ProcessingResult>(`/api/process/lead/${leadId}`);
  return data;
}

export async function processAll(): Promise<ProcessAllResponse> {
  const { data } = await client.post<ProcessAllResponse>('/api/process/all');
  return data;
}

export async function getProcessingStatus(): Promise<ProcessingStatus> {
  const { data } = await client.get<ProcessingStatus>('/api/process/status');
  return data;
}

export async function getProcessingResults(leadId: string): Promise<ProcessingResult> {
  const { data } = await client.get<ProcessingResult>(`/api/process/results/${leadId}`);
  return data;
}
