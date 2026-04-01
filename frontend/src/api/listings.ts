import client from './client';
import type { Listing } from '../types/listing';

export async function fetchListings(): Promise<Listing[]> {
  const { data } = await client.get<Listing[]>('/api/listings/');
  return data;
}

export async function fetchListing(id: string): Promise<Listing> {
  const { data } = await client.get<Listing>(`/api/listings/${id}`);
  return data;
}
