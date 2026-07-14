import { useEffect, useMemo, useState } from 'react';
import { useParams } from 'react-router-dom';
import { motion } from 'framer-motion';
import { FiDownload, FiLayers, FiPackage, FiRefreshCcw, FiShare2 } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { getProjectArchitecture, type ArchitectureAnalysisResponse } from '../api/githubApi';

const graphKeys = [
  { key: 'folder_tree', label: 'Folder Tree' },
  { key: 'dependency_graph', label: 'Dependency Graph' },
  { key: 'import_graph', label: 'Import Graph' },
  { key: 'module_graph', label: 'Module Graph' },
  { key: 'call_graph', label: 'Call Graph' },
  { key: 'api_graph', label: 'API Graph' },
] as const;

export default function ArchitecturePage() {
  const { projectId } = useParams();
  const [analysis, setAnalysis] = useState<ArchitectureAnalysisResponse | null>(null);
  const [error, setError] = useState('');
  const [activeGraph, setActiveGraph] = useState<(typeof graphKeys)[number]['key']>('dependency_graph');

  useEffect(() => {
    const load = async () => {
      if (!projectId) return;
      try {
        const response = await getProjectArchitecture(projectId);
        setAnalysis(response);
      } catch (err: any) {
        setError(err?.response?.data?.detail || 'Architecture analysis failed.');
      }
    };
    load();
  }, [projectId]);

  const stats = useMemo(() => analysis?.statistics ?? {}, [analysis]);

  const exportDiagram = (graphKey: string) => {
    if (!analysis) return;
    const content = analysis.graphs?.[graphKey] ?? analysis.mermaid_diagram;
    const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${analysis.project_name}-${graphKey}.mmd`;
    link.click();
    URL.revokeObjectURL(url);
  };

  if (error) {
    return <div className="rounded-3xl border border-rose-500/20 bg-rose-500/10 p-6 text-rose-300">{error}</div>;
  }

  if (!analysis) {
    return <div className="rounded-3xl border border-white/10 bg-slate-900/70 p-10 text-slate-400">Loading architecture overview…</div>;
  }

  return (
    <div>
      <PageHeader title="Architecture Visualization" description="Generate Mermaid-based architecture maps, statistics, and graph exports for your project." />

      <div className="mb-6 grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {[
          { title: 'Folders', value: stats.folder_count ?? 0, hint: 'Directories discovered' },
          { title: 'Files', value: stats.file_count ?? 0, hint: 'Source files inspected' },
          { title: 'Endpoints', value: stats.endpoint_count ?? 0, hint: 'Routes detected' },
          { title: 'Functions', value: stats.function_count ?? 0, hint: 'Function definitions' },
        ].map((card) => (
          <motion.div key={card.title} initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-5 shadow-glow">
            <p className="text-sm text-slate-400">{card.title}</p>
            <p className="mt-2 text-2xl font-semibold text-white">{card.value}</p>
            <p className="mt-1 text-sm text-slate-500">{card.hint}</p>
          </motion.div>
        ))}
      </div>

      <div className="grid gap-4 lg:grid-cols-[1.2fr_0.8fr]">
        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h3 className="text-lg font-semibold text-white">Architecture Summary</h3>
              <p className="mt-2 text-sm text-slate-400">{analysis.architecture_summary}</p>
            </div>
            <div className="rounded-2xl border border-cyan-500/20 bg-cyan-500/10 px-3 py-2 text-sm text-cyan-300">{analysis.frameworks.join(', ') || 'No frameworks detected'}</div>
          </div>
          <div className="mt-6 grid gap-3 md:grid-cols-2">
            {Object.entries(analysis.languages).map(([name, count]) => (
              <div key={name} className="rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-sm text-slate-300">
                <span className="text-white">{name}</span> — {count}
              </div>
            ))}
          </div>
        </motion.div>

        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <h3 className="text-lg font-semibold text-white">Entry Points</h3>
          <div className="mt-4 space-y-2">
            {analysis.entry_points.map((entry) => (
              <div key={entry} className="rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-sm text-slate-300">{entry}</div>
            ))}
          </div>
        </motion.div>
      </div>

      <div className="mt-6 rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h3 className="text-lg font-semibold text-white">Mermaid Diagrams</h3>
            <p className="mt-2 text-sm text-slate-400">Switch between generated views and export the selected diagram.</p>
          </div>
          <div className="flex flex-wrap gap-2">
            {graphKeys.map((graph) => (
              <button key={graph.key} onClick={() => setActiveGraph(graph.key)} className={`rounded-2xl px-3 py-2 text-sm transition ${activeGraph === graph.key ? 'bg-cyan-500 text-white' : 'border border-white/10 bg-slate-950/70 text-slate-300'}`}>
                {graph.label}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-6 rounded-2xl border border-white/10 bg-slate-950/70 p-4">
          <div className="mb-4 flex flex-wrap items-center gap-2 text-sm text-slate-400">
            <FiLayers size={16} />
            <span>Active view: {graphKeys.find((graph) => graph.key === activeGraph)?.label}</span>
          </div>
          <pre className="whitespace-pre-wrap rounded-2xl border border-white/10 bg-slate-900/80 p-4 text-sm text-slate-300">{analysis.graphs?.[activeGraph] ?? analysis.mermaid_diagram}</pre>
          <div className="mt-4 flex flex-wrap gap-3">
            <button onClick={() => exportDiagram(activeGraph)} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/20 bg-cyan-500/10 px-3 py-2 text-sm font-medium text-cyan-300 hover:bg-cyan-500/20">
              <FiDownload size={16} /> Export Mermaid
            </button>
            <button onClick={() => navigator.clipboard.writeText(analysis.graphs?.[activeGraph] ?? analysis.mermaid_diagram)} className="inline-flex items-center gap-2 rounded-2xl border border-white/10 bg-slate-900 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800">
              <FiShare2 size={16} /> Copy to clipboard
            </button>
          </div>
        </div>
      </div>

      <div className="mt-6 grid gap-4 xl:grid-cols-3">
        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <h3 className="text-lg font-semibold text-white">Folder Tree</h3>
          <pre className="mt-4 whitespace-pre-wrap text-sm text-slate-400">{analysis.folder_tree}</pre>
        </motion.div>
        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <h3 className="text-lg font-semibold text-white">API Endpoints</h3>
          <div className="mt-3 space-y-2">
            {analysis.api_endpoints.map((endpoint, index) => (
              <div key={`${endpoint.method}-${endpoint.path}-${index}`} className="rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-sm text-slate-300">
                <span className="mr-2 text-cyan-300">{endpoint.method}</span>{endpoint.path}
              </div>
            ))}
          </div>
        </motion.div>
        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <h3 className="text-lg font-semibold text-white">Graph Relationships</h3>
          <div className="mt-3 space-y-2">
            {analysis.dependency_graph.slice(0, 8).map((item, index) => (
              <div key={`${item.source}-${item.target}-${index}`} className="rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-sm text-slate-300">{item.source} → {item.target}</div>
            ))}
          </div>
        </motion.div>
      </div>
    </div>
  );
}
