import { NavLink, Outlet } from 'react-router-dom';
import { motion } from 'framer-motion';
import { FiBarChart2, FiUploadCloud, FiFolder, FiGithub, FiMessageSquare, FiSettings, FiGitBranch, FiBookOpen, FiShield, FiCode, FiLock, FiFileText, FiCpu, FiSearch } from 'react-icons/fi';

const links = [
  { to: '/', label: 'Dashboard', icon: FiBarChart2 },
  { to: '/upload', label: 'Upload', icon: FiUploadCloud },
  { to: '/import/github', label: 'GitHub Import', icon: FiGithub },
  { to: '/projects', label: 'Projects', icon: FiFolder },
  { to: '/chat', label: 'Chat', icon: FiMessageSquare },
  { to: '/settings', label: 'Settings', icon: FiSettings },
  { to: '/architecture', label: 'Architecture', icon: FiGitBranch },
  { to: '/documentation', label: 'Documentation', icon: FiBookOpen },
  { to: '/code-review', label: 'Code Review', icon: FiShield },
  { to: '/test-generator', label: 'Test Generator', icon: FiCode },
  { to: '/security-scan', label: 'Security Scan', icon: FiLock },
  { to: '/repository-summary', label: 'Repository Summary', icon: FiFileText },
  { to: '/refactoring', label: 'Refactoring', icon: FiCpu },
  { to: '/search', label: 'Search', icon: FiSearch }
];

export default function Layout() {
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <div className="mx-auto flex max-w-7xl flex-col lg:flex-row">
        <aside className="w-full border-b border-white/10 bg-slate-900/70 p-4 backdrop-blur lg:sticky lg:top-0 lg:h-screen lg:w-72 lg:border-b-0 lg:border-r">
          <div className="mb-8">
            <p className="text-sm uppercase tracking-[0.3em] text-cyan-400">AI Codebase Assistant</p>
            <h1 className="mt-2 text-2xl font-semibold">Developer Workspace</h1>
          </div>
          <nav className="space-y-2">
            {links.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-2xl px-4 py-3 text-sm font-medium transition ${
                    isActive
                      ? 'bg-cyan-500/20 text-cyan-300 shadow-lg shadow-cyan-500/10'
                      : 'text-slate-300 hover:bg-white/5 hover:text-white'
                  }`
                }
              >
                <Icon size={18} />
                {label}
              </NavLink>
            ))}
          </nav>
        </aside>
        <main className="flex-1 p-4 sm:p-6 lg:p-8">
          <motion.div initial={{ opacity: 0, y: 18 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.35 }}>
            <Outlet />
          </motion.div>
        </main>
      </div>
    </div>
  );
}
