import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Building2, Users, History, Zap } from 'lucide-react';

const navItems = [
  { to: '/', icon: LayoutDashboard, label: 'Dashboard' },
  { to: '/listings', icon: Building2, label: 'Listings' },
  { to: '/agents', icon: Users, label: 'Agents' },
  { to: '/sync', icon: History, label: 'Sync History' },
];

export function Sidebar() {
  return (
    <aside className="w-56 bg-slate-900 text-white flex flex-col min-h-screen">
      <div className="px-4 py-5 border-b border-slate-700">
        <div className="flex items-center gap-2">
          <Zap className="w-6 h-6 text-blue-400" />
          <div>
            <h1 className="text-sm font-bold leading-tight">AI Sales Ops</h1>
            <p className="text-xs text-slate-400">Innate AI Consulting</p>
          </div>
        </div>
      </div>
      <nav className="flex-1 p-3 space-y-1">
        {navItems.map(({ to, icon: Icon, label }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) =>
              `flex items-center gap-3 px-3 py-2 rounded-md text-sm transition-colors ${
                isActive
                  ? 'bg-blue-600 text-white'
                  : 'text-slate-300 hover:bg-slate-800 hover:text-white'
              }`
            }
          >
            <Icon className="w-4 h-4" />
            {label}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}
