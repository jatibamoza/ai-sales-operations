export const PRIORITY_COLORS: Record<string, string> = {
  Hot: 'bg-red-100 text-red-800',
  Warm: 'bg-orange-100 text-orange-800',
  Cold: 'bg-blue-100 text-blue-800',
};

export const STATUS_COLORS: Record<string, string> = {
  New: 'bg-gray-100 text-gray-700',
  Working: 'bg-blue-100 text-blue-800',
  Completed: 'bg-green-100 text-green-800',
  Error: 'bg-red-100 text-red-800',
};

export const PROCESSING_STATUS_COLORS: Record<string, string> = {
  pending: 'bg-gray-100 text-gray-600',
  processing: 'bg-yellow-100 text-yellow-800',
  completed: 'bg-green-100 text-green-800',
  error: 'bg-red-100 text-red-800',
};

export const FLAG_STYLES: Record<string, string> = {
  spam: 'bg-red-100 text-red-700',
  duplicate: 'bg-yellow-100 text-yellow-700',
  returning_prospect: 'bg-purple-100 text-purple-700',
  referred: 'bg-green-100 text-green-700',
  urgent: 'bg-orange-100 text-orange-700',
  competitor_mention: 'bg-slate-100 text-slate-700',
};
