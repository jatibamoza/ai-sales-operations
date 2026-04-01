import { FLAG_STYLES } from '../../utils/constants';

export function FlagBadge({ flag }: { flag: string }) {
  const style = FLAG_STYLES[flag] || 'bg-gray-100 text-gray-600';
  const label = flag.replace(/_/g, ' ');
  return <span className={`px-2 py-0.5 rounded text-xs font-medium ${style}`}>{label}</span>;
}
