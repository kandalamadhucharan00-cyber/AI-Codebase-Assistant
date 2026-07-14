import { useEffect, useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { FiAlertTriangle, FiCheckCircle, FiSearch, FiShield } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { getProjectCodeReview, type CodeReviewResponse } from '../api/reviewApi';

export default function CodeReviewPage() {
  const { projects } = useProjects();
  const [query, setQuery] = useState('Review this repository for security and maintainability issues.');
  const [review, setReview] = useState<CodeReviewResponse | null>(null);

  useEffect(() => {
    const activeProject = projects[0];
    if (!activeProject) return;
    const loadReview = async () => {
      try {
        const response = await getProjectCodeReview(activeProject.id);
        setReview(response);
      } catch {
        setReview(null);
      }
    };
    loadReview();
  }, [projects]);

  const computedReview = useMemo(() => {
    const projectNames = projects.length > 0 ? projects.map((project) => project.name).join(', ') : 'your current workspace';

    return {
      summary: `${projectNames} appears to be a modern AI-enabled codebase with ingestion, indexing, and chat workflows. The main risks are around dependency hygiene, secret handling, and ensuring that imported repositories are sanitized before indexing.`,
      findings: [
        'Validate environment variables and avoid committing secrets to the repository.',
        'Ensure imported repositories are cleaned of heavy artifacts before indexing.',
        'Review dependency pinning and update policy for long-term maintainability.'
      ],
      recommendations: [
        'Add automated secret scanning and dependency auditing to CI.',
        'Enforce repository size controls and artifact stripping during import.',
        'Introduce test coverage and code review gates for all changes.'
      ]
    };
  }, [projects]);

  const displayReview = review ?? {
    summary: computedReview.summary,
    findings: computedReview.findings.map((finding) => ({ severity: 'info', title: finding, details: finding })),
    recommendations: computedReview.recommendations,
    metrics: { files: 0, classes: 0, functions: 0, lines: 0 },
    status: 'fallback'
  };

  return (
    <div>
      <PageHeader title="Code Review" description="AI-assisted review guidance for repository health, security, and maintainability." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex items-center gap-3 text-cyan-300">
          <FiShield size={20} />
          <h3 className="text-xl font-semibold text-white">Repository Review Assistant</h3>
        </div>
        <textarea value={query} onChange={(event) => setQuery(event.target.value)} className="mt-4 min-h-24 w-full rounded-2xl border border-white/10 bg-slate-950 px-4 py-3 text-sm text-white outline-none" />
        <div className="mt-4 flex items-center gap-2 rounded-2xl border border-cyan-500/20 bg-cyan-500/10 px-4 py-3 text-sm text-cyan-300">
          <FiSearch />
          <span>Prompt prepared for review: {query}</span>
        </div>

        <div className="mt-6 grid gap-4 lg:grid-cols-2">
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <div className="flex items-center gap-2 text-amber-300">
              <FiAlertTriangle />
              <span className="font-medium">Review Summary</span>
            </div>
            <p className="mt-3 text-sm leading-7 text-slate-400">{displayReview.summary}</p>
          </div>
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <div className="flex items-center gap-2 text-emerald-300">
              <FiCheckCircle />
              <span className="font-medium">Recommended Actions</span>
            </div>
            <ul className="mt-3 space-y-2 text-sm text-slate-400">
              {displayReview.recommendations.map((item) => (
                <li key={item} className="rounded-xl border border-white/10 bg-slate-900/70 px-3 py-2">{item}</li>
              ))}
            </ul>
          </div>
        </div>
      </motion.div>
    </div>
  );
}
