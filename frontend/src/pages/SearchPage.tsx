import { useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { FiSearch, FiFileText } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { searchProject, type UniversalSearchItem, type UniversalSearchResponse } from '../api/searchApi';

const searchTypes = ['files', 'functions', 'classes', 'variables', 'comments', 'markdown', 'configuration'];

export default function SearchPage() {
  const navigate = useNavigate();
  const { projects } = useProjects();
  const [selectedProjectId, setSelectedProjectId] = useState(projects[0]?.id ?? '');
  const [query, setQuery] = useState('');
  const [activeTypes, setActiveTypes] = useState<string[]>(searchTypes);
  const [results, setResults] = useState<UniversalSearchItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState<UniversalSearchResponse | null>(null);

  const projectOptions = useMemo(() => projects, [projects]);

  const toggleType = (type: string) => {
    setActiveTypes((current) => (current.includes(type) ? current.filter((item) => item !== type) : [...current, type]));
  };

  const handleSearch = async () => {
    if (!selectedProjectId || !query.trim()) return;
    setLoading(true);
    try {
      const response = await searchProject(selectedProjectId, query.trim(), activeTypes);
      setSummary(response);
      setResults(response.results);
    } finally {
      setLoading(false);
    }
  };

  const openFile = (filePath: string) => {
    navigate(`/projects?file=${encodeURIComponent(filePath)}`);
  };

  return (
    <div>
      <PageHeader title="Universal Search" description="Vector search across files, functions, classes, variables, comments, markdown, and configuration." />
      <div className="rounded-3xl border border-white/10 bg-slate-900/70 p-4 shadow-glow">
        <div className="flex flex-wrap items-center gap-3">
          <select value={selectedProjectId} onChange={(event) => setSelectedProjectId(event.target.value)} className="rounded-2xl border border-white/10 bg-slate-950 px-3 py-2 text-sm text-white">
            {projectOptions.map((project) => (
              <option key={project.id} value={project.id}>{project.name}</option>
            ))}
          </select>
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search the codebase semantically" className="min-w-[280px] flex-1 rounded-2xl border border-white/10 bg-slate-950 px-4 py-2 text-sm text-white outline-none" />
          <button onClick={handleSearch} className="inline-flex items-center gap-2 rounded-2xl bg-cyan-500 px-4 py-2 text-sm font-medium text-white hover:bg-cyan-400">
            <FiSearch size={16} /> Search
          </button>
        </div>
        <div className="mt-4 flex flex-wrap gap-2">
          {searchTypes.map((type) => (
            <button key={type} onClick={() => toggleType(type)} className={`rounded-full px-3 py-1 text-sm ${activeTypes.includes(type) ? 'bg-cyan-500/20 text-cyan-300' : 'bg-slate-950 text-slate-400'}`}>
              {type}
            </button>
          ))}
        </div>
      </div>

      {summary ? (
        <div className="mt-4 rounded-2xl border border-white/10 bg-slate-950/70 p-4 text-sm text-slate-300">
          Showing {results.length} matches for “{summary.query}”.
          {Object.entries(summary.counts).map(([name, count]) => (
            <span key={name} className="ml-3 rounded-full border border-white/10 px-2 py-1">{name}: {count}</span>
          ))}
        </div>
      ) : null}

      <div className="mt-4 space-y-3">
        {loading ? <div className="rounded-2xl border border-white/10 bg-slate-900/70 p-6 text-slate-400">Searching…</div> : null}
        {!loading && results.length === 0 ? <div className="rounded-2xl border border-dashed border-white/10 bg-slate-900/70 p-6 text-slate-400">No matches yet. Try a different query.</div> : null}
        {results.map((item) => (
          <motion.div key={item.id} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} className="rounded-2xl border border-white/10 bg-slate-900/70 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex items-center gap-2 text-cyan-300">
                <FiFileText size={16} />
                <span className="font-medium">{item.file_path}</span>
              </div>
              <div className="text-sm text-slate-400">{item.search_type} • score {item.score.toFixed(3)}</div>
            </div>
            <p className="mt-3 text-sm leading-7 text-slate-300">{item.snippet}</p>
            <button onClick={() => openFile(item.file_path)} className="mt-3 text-sm text-cyan-300 hover:text-cyan-200">Open file</button>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
