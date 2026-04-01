import { PRIORITY_COLORS } from '../../utils/constants';

export function PriorityBadge({ priority }: { priority: string | null }) {
  if (!priority) return <span className="px-2 py-0.5 rounded text-xs bg-gray-100 text-gray-500">Unrated</span>;
  const colors = PRIORITY_COLORS[priority] || 'bg-gray-100 text-gray-700';
  return <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${colors}`}>{priority}</span>;
}
