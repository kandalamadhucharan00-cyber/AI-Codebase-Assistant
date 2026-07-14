import { motion } from 'framer-motion';
import { FiBarChart2, FiFolder, FiHardDrive, FiRefreshCw } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import StatCard from '../components/StatCard';
import { useProjects } from '../hooks/useProjects';

export default function DashboardPage() {
  const { projects } = useProjects();

  const indexedProjects = projects.filter((project) => project.indexed).length;
  const totalFiles = projects.reduce((sum, project) => sum + (project.filesCount || 0), 0);
  const lastIndexed = projects.find((project) => project.indexedAt)?.indexedAt;

  return (
    <div>
      <PageHeader title="Dashboard" description="Track project ingestion, indexing progress, and workspace health at a glance." />
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <StatCard title="Total Projects" value={projects.length} hint="Projects uploaded to the workspace" icon={<FiFolder size={18} />} />
        <StatCard title="Indexed Projects" value={indexedProjects} hint="Projects with vectorized content" icon={<FiBarChart2 size={18} />} />
        <StatCard title="Total Files" value={totalFiles} hint="Files discovered across uploaded projects" icon={<FiHardDrive size={18} />} />
        <StatCard title="Last Indexed" value={lastIndexed ? new Date(lastIndexed).toLocaleDateString() : '—'} hint="Most recent successful indexing run" icon={<FiRefreshCw size={18} />} />
      </div>

      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="mt-8 rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <h3 className="text-lg font-semibold text-white">Workspace Overview</h3>
        <p className="mt-2 text-sm text-slate-400">The workspace is ready for uploads, indexing, and intelligent codebase chat conversations.</p>
        <div className="mt-6 grid gap-4 lg:grid-cols-2">
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <p className="text-sm text-slate-400">Primary workflow</p>
            <p className="mt-2 text-lg font-medium text-white">Upload a ZIP archive, scan it, index it, then ask questions in chat.</p>
          </div>
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <p className="text-sm text-slate-400">Current status</p>
            <p className="mt-2 text-lg font-medium text-white">{projects.length > 0 ? 'Projects are available for interaction.' : 'No projects yet—start by uploading a ZIP.'}</p>
          </div>
        </div>
      </motion.div>
    </div>
  );
}
