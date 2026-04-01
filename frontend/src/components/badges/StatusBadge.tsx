import { STATUS_COLORS, PROCESSING_STATUS_COLORS } from '../../utils/constants';

export function StatusBadge({ status }: { status: string }) {
  const colors = STATUS_COLORS[status] || PROCESSING_STATUS_COLORS[status] || 'bg-gray-100 text-gray-600';
  return <span className={`px-2 py-0.5 rounded text-xs font-medium ${colors}`}>{status}</span>;
}
