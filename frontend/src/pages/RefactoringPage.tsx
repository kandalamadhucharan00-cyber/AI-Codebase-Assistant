import { useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { FiCpu, FiDownload, FiStar } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { refactorCode, type RefactoringResponse } from '../api/refactoringApi';

const quickRequests = [
  'Improve this function.',
  'Optimize this class.',
  'Reduce complexity.',
  'Improve readability.',
  'Follow SOLID principles.',
  'Generate improved code.'
];

export default function RefactoringPage() {
  const { projects } = useProjects();
  const [code, setCode] = useState(`def add_numbers(a, b):\n    if a is None:\n        return b\n    if b is None:\n        return a\n    return a + b\n`);
  const [requestText, setRequestText] = useState('Improve readability and reduce complexity.');
  const [response, setResponse] = useState<RefactoringResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const activeProject = useMemo(() => projects[0], [projects]);

  const handleRefactor = async () => {
    if (!activeProject) {
      setError('Upload or import a project before refactoring code.');
      return;
    }

    setLoading(true);
    setError('');
    try {
      const result = await refactorCode(activeProject.id, { code, request_text: requestText });
      setResponse(result);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Refactoring failed.');
    } finally {
      setLoading(false);
    }
  };

  const handleExport = () => {
    if (!response) return;
    const blob = new Blob([response.improved_code], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'refactored-code.py';
    link.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div>
      <PageHeader title="AI Refactoring Assistant" description="Improve functions and classes with targeted refactoring prompts, side-by-side diffs, and highlighted changes." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3 text-cyan-300">
            <FiCpu size={22} />
            <div>
              <h3 className="text-xl font-semibold text-white">Refactor code with intent</h3>
              <p className="text-sm text-slate-400">Ask for readability, optimization, SOLID alignment, or complexity reduction and get improved code instantly.</p>
            </div>
          </div>
          <div className="flex gap-2">
            <button onClick={handleRefactor} disabled={loading} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20 disabled:cursor-not-allowed disabled:opacity-60">
              <FiStar size={16} />
              {loading ? 'Refactoring…' : 'Refactor Code'}
            </button>
            <button onClick={handleExport} disabled={!response} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20 disabled:cursor-not-allowed disabled:opacity-60">
              <FiDownload size={16} />
              Export Code
            </button>
          </div>
        </div>

        <div className="mt-6 grid gap-4 lg:grid-cols-[0.95fr_1.05fr]">
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <div className="text-sm font-medium text-white">Refactoring request</div>
            <textarea value={requestText} onChange={(event) => setRequestText(event.target.value)} className="mt-3 min-h-24 w-full rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-sm text-white outline-none" />
            <div className="mt-3 flex flex-wrap gap-2">
              {quickRequests.map((item) => (
                <button key={item} onClick={() => setRequestText(item)} className="rounded-full border border-white/10 bg-slate-900 px-3 py-1 text-xs text-slate-300 transition hover:border-cyan-400 hover:text-cyan-300">
                  {item}
                </button>
              ))}
            </div>
            <div className="mt-4 text-sm font-medium text-white">Source code</div>
            <textarea value={code} onChange={(event) => setCode(event.target.value)} className="mt-3 min-h-60 w-full rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 font-mono text-sm text-white outline-none" />
          </div>

          <div className="space-y-4">
            {error ? <div className="rounded-2xl border border-rose-500/20 bg-rose-500/10 p-4 text-sm text-rose-300">{error}</div> : null}
            {response ? (
              <>
                <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                  <div className="text-sm font-medium text-white">Improved code</div>
                  <pre className="mt-3 whitespace-pre-wrap rounded-2xl border border-white/10 bg-slate-900 p-4 font-mono text-sm leading-7 text-slate-300">{response.improved_code}</pre>
                </div>
                <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                  <div className="text-sm font-medium text-white">Highlighted changes</div>
                  <div className="mt-3 flex flex-wrap gap-2">
                    {response.highlights.map((highlight) => (
                      <span key={highlight} className="rounded-full border border-cyan-500/20 bg-cyan-500/10 px-3 py-1 text-xs text-cyan-300">{highlight}</span>
                    ))}
                  </div>
                </div>
                <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                  <div className="text-sm font-medium text-white">Side-by-side comparison</div>
                  <pre className="mt-3 whitespace-pre-wrap rounded-2xl border border-white/10 bg-slate-900 p-4 font-mono text-sm leading-7 text-slate-300">{response.comparison}</pre>
                </div>
              </>
            ) : (
              <div className="rounded-2xl border border-dashed border-white/10 bg-slate-950/70 p-6 text-sm text-slate-400">Enter a snippet and request a refactoring goal to generate improved code and a comparison diff.</div>
            )}
          </div>
        </div>
      </motion.div>
    </div>
  );
}
