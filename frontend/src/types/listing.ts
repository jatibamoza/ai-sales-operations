export interface Listing {
  id: string;
  building: string;
  operator: string;
  area: string;
  postcode: string;
  capacity: string;
  price_per_desk: number;
  available_from: string;
  amenities: string[];
  notes: string;
}
