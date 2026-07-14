import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { FiCheckCircle, FiClock, FiFolder, FiMessageSquare, FiRefreshCw, FiTrash2 } from 'react-icons/fi';
import type { ProjectRecord } from '../api/projectApi';

interface ProjectCardProps {
  project: ProjectRecord;
  onDelete: (projectId: string) => void;
  onReindex: (projectId: string) => void;
}

export default function ProjectCard({ project, onDelete, onReindex }: ProjectCardProps) {
  return (
    <motion.article
      whileHover={{ y: -4, scale: 1.01 }}
      className="rounded-3xl border border-white/10 bg-slate-900/70 p-5 shadow-glow"
    >
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            <FiFolder className="text-cyan-400" />
            <h3 className="text-lg font-semibold text-white">{project.name}</h3>
          </div>
          <p className="mt-2 text-sm text-slate-400">ID: {project.id}</p>
          <p className="mt-1 text-sm text-slate-400">Uploaded: {new Date(project.uploadedAt).toLocaleString()}</p>
          {project.indexedAt ? <p className="mt-1 text-sm text-slate-400">Indexed: {new Date(project.indexedAt).toLocaleString()}</p> : null}
        </div>
        <div className={`rounded-full px-3 py-1 text-xs font-medium ${project.indexed ? 'bg-emerald-500/15 text-emerald-300' : 'bg-amber-500/15 text-amber-300'}`}>
          {project.indexed ? 'Indexed' : 'Pending'}
        </div>
      </div>

      <div className="mt-6 flex flex-wrap gap-3">
        <Link to={`/chat?projectId=${project.id}`} className="inline-flex items-center gap-2 rounded-2xl bg-cyan-500/15 px-3 py-2 text-sm font-medium text-cyan-300 hover:bg-cyan-500/25">
          <FiMessageSquare /> Open Chat
        </Link>
        <button onClick={() => onReindex(project.id)} className="inline-flex items-center gap-2 rounded-2xl border border-white/10 px-3 py-2 text-sm text-slate-200 hover:bg-white/5">
          <FiRefreshCw /> Reindex
        </button>
        <button onClick={() => onDelete(project.id)} className="inline-flex items-center gap-2 rounded-2xl border border-rose-500/20 px-3 py-2 text-sm text-rose-300 hover:bg-rose-500/10">
          <FiTrash2 /> Delete
        </button>
      </div>
    </motion.article>
  );
}
