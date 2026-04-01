import { useState, useEffect } from 'react';
import { MapPin, Tag } from 'lucide-react';
import { fetchListings } from '../api/listings';
import { LoadingSpinner } from '../components/shared/LoadingSpinner';
import { formatCurrency } from '../utils/formatters';
import type { Listing } from '../types/listing';

export function ListingsPage() {
  const [listings, setListings] = useState<Listing[]>([]);
  const [loading, setLoading] = useState(true);
  const [areaFilter, setAreaFilter] = useState('All');

  useEffect(() => {
    fetchListings().then(setListings).finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingSpinner message="Loading listings..." />;

  const areas = ['All', ...new Set(listings.map(l => l.area))].sort();
  const filtered = areaFilter === 'All' ? listings : listings.filter(l => l.area === areaFilter);

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Office Listings</h1>
        <select
          value={areaFilter}
          onChange={e => setAreaFilter(e.target.value)}
          className="px-3 py-1.5 border rounded-md text-sm bg-white"
        >
          {areas.map(a => <option key={a} value={a}>{a}</option>)}
        </select>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {filtered.map(listing => (
          <div key={listing.id} className="bg-white rounded-lg border hover:shadow-md transition-shadow p-5">
            <div className="flex items-start justify-between mb-2">
              <div>
                <h3 className="font-semibold text-gray-900">{listing.building}</h3>
                <p className="text-sm text-gray-500">{listing.operator}</p>
              </div>
              <span className="text-xs bg-gray-100 text-gray-600 px-2 py-0.5 rounded">{listing.id}</span>
            </div>
            <div className="flex items-center gap-1 text-sm text-gray-600 mb-1">
              <MapPin className="w-3.5 h-3.5" /> {listing.area} &middot; {listing.postcode}
            </div>
            <div className="flex items-center gap-3 text-sm mb-3">
              <span className="font-medium text-blue-700">{formatCurrency(listing.price_per_desk)}/desk/mo</span>
              <span className="text-gray-500">{listing.capacity}</span>
            </div>
            <div className="flex flex-wrap gap-1 mb-3">
              {listing.amenities.map(a => (
                <span key={a} className="flex items-center gap-0.5 text-xs bg-slate-100 text-slate-600 px-1.5 py-0.5 rounded">
                  <Tag className="w-3 h-3" />{a}
                </span>
              ))}
            </div>
            {listing.notes && (
              <p className="text-xs text-gray-500 italic">{listing.notes}</p>
            )}
            <div className="mt-2 text-xs text-gray-400">
              Available: {listing.available_from}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
