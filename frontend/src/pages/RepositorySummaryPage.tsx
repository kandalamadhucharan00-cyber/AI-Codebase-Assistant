import { useEffect, useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { FiDownload, FiFileText, FiLayers, FiPackage, FiServer, FiShield, FiStar, FiTarget, FiFolder } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { getRepositorySummary, type RepositorySummaryResponse } from '../api/repositorySummaryApi';

export default function RepositorySummaryPage() {
  const { projects } = useProjects();
  const [summary, setSummary] = useState<RepositorySummaryResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const activeProject = useMemo(() => projects[0], [projects]);

  useEffect(() => {
    const loadSummary = async () => {
      if (!activeProject) return;
      setLoading(true);
      setError('');
      try {
        const response = await getRepositorySummary(activeProject.id);
        setSummary(response);
      } catch (err: any) {
        setError(err?.response?.data?.detail || 'Repository summary generation failed.');
      } finally {
        setLoading(false);
      }
    };

    loadSummary();
  }, [activeProject]);

  const handleExport = () => {
    if (!summary) return;
    const blob = new Blob([summary.markdown], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${summary.project_name || 'repository'}-summary.md`;
    link.click();
    URL.revokeObjectURL(url);
  };

  if (!activeProject) {
    return <div className="rounded-3xl border border-white/10 bg-slate-900/70 p-8 text-slate-400">Upload or import a project to generate a repository summary.</div>;
  }

  return (
    <div>
      <PageHeader title="Repository Summary" description="Generate an at-a-glance, exportable overview of purpose, structure, architecture, and key code surfaces." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3 text-cyan-300">
            <FiStar size={22} />
            <div>
              <h3 className="text-xl font-semibold text-white">Auto-generated repository intelligence</h3>
              <p className="text-sm text-slate-400">The summary blends repository scanning, framework detection, and architecture heuristics into a polished report.</p>
            </div>
          </div>
          <button onClick={handleExport} disabled={!summary} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20 disabled:cursor-not-allowed disabled:opacity-60">
            <FiDownload size={16} />
            Export Markdown
          </button>
        </div>

        {error ? <div className="mt-6 rounded-2xl border border-rose-500/20 bg-rose-500/10 p-4 text-sm text-rose-300">{error}</div> : null}

        {loading ? <div className="mt-6 rounded-2xl border border-white/10 bg-slate-950/70 p-6 text-slate-400">Generating repository summary…</div> : null}

        {summary ? (
          <div className="mt-6 space-y-4">
            <div className="grid gap-4 lg:grid-cols-3">
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="flex items-center gap-2 text-sm font-medium text-white"><FiTarget /> Project purpose</div>
                <p className="mt-3 text-sm leading-7 text-slate-400">{summary.project_purpose}</p>
              </div>
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="flex items-center gap-2 text-sm font-medium text-white"><FiFolder /> Structure</div>
                <div className="mt-3 flex flex-wrap gap-2">
                  {summary.folder_structure.slice(0, 8).map((folder) => (
                    <span key={folder} className="rounded-full border border-cyan-500/20 bg-cyan-500/10 px-3 py-1 text-xs text-cyan-300">{folder}</span>
                  ))}
                </div>
              </div>
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="flex items-center gap-2 text-sm font-medium text-white"><FiPackage /> Technologies</div>
                <div className="mt-3 flex flex-wrap gap-2">
                  {summary.technologies.map((tech) => (
                    <span key={tech} className="rounded-full border border-fuchsia-500/20 bg-fuchsia-500/10 px-3 py-1 text-xs text-fuchsia-300">{tech}</span>
                  ))}
                </div>
              </div>
            </div>

            <div className="grid gap-4 lg:grid-cols-2">
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="flex items-center gap-2 text-sm font-medium text-white"><FiServer /> API surface</div>
                <div className="mt-3 space-y-2">
                  {summary.api_endpoints.slice(0, 8).map((endpoint, index) => (
                    <div key={`${endpoint.method}-${endpoint.path}-${index}`} className="rounded-2xl border border-white/10 bg-slate-900 px-3 py-2 text-sm text-slate-300">
                      <span className="mr-2 text-cyan-300">{endpoint.method}</span>{endpoint.path}
                    </div>
                  ))}
                </div>
              </div>
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="flex items-center gap-2 text-sm font-medium text-white"><FiShield /> Security & data</div>
                <div className="mt-3 space-y-2 text-sm text-slate-400">
                  <div className="rounded-2xl border border-white/10 bg-slate-900 px-3 py-2">Database: {summary.database.length ? summary.database.join(', ') : 'None detected'}</div>
                  <div className="rounded-2xl border border-white/10 bg-slate-900 px-3 py-2">Authentication: {summary.authentication.length ? summary.authentication.join(', ') : 'None detected'}</div>
                </div>
              </div>
            </div>

            <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
              <div className="flex items-center gap-2 text-sm font-medium text-white"><FiLayers /> Architecture overview</div>
              <p className="mt-3 text-sm leading-7 text-slate-400">{summary.overall_architecture}</p>
            </div>

            <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
              <div className="flex items-center gap-2 text-sm font-medium text-white"><FiFileText /> Markdown export preview</div>
              <pre className="mt-3 whitespace-pre-wrap rounded-2xl border border-white/10 bg-slate-900 p-4 text-sm leading-7 text-slate-300">{summary.markdown}</pre>
            </div>
          </div>
        ) : null}
      </motion.div>
    </div>
  );
}
