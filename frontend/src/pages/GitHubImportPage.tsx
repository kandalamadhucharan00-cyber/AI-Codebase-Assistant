import { useState } from 'react';
import { motion } from 'framer-motion';
import { FiGithub, FiLoader, FiCheckCircle } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { importGitHubRepository, type GitHubImportResponse } from '../api/githubApi';
import { useProjects } from '../hooks/useProjects';
import type { ProjectRecord } from '../api/projectApi';

export default function GitHubImportPage() {
  const { upsertProject } = useProjects();
  const [repositoryUrl, setRepositoryUrl] = useState('https://github.com/tiangolo/fastapi');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [result, setResult] = useState<GitHubImportResponse | null>(null);

  const handleImport = async () => {
    setLoading(true);
    setError('');
    setResult(null);
    try {
      const response = await importGitHubRepository(repositoryUrl);
      const project: ProjectRecord = {
        id: response.project_id,
        name: response.repository,
        status: 'imported',
        uploadedAt: new Date().toISOString(),
        indexed: true
      };
      upsertProject(project);
      setResult(response);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'GitHub import failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <PageHeader title="GitHub Import" description="Import a public GitHub repository directly into your AI codebase workspace." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex items-center gap-3 text-cyan-300">
          <FiGithub size={22} />
          <h3 className="text-xl font-semibold text-white">Repository URL</h3>
        </div>
        <input
          value={repositoryUrl}
          onChange={(event) => setRepositoryUrl(event.target.value)}
          className="mt-4 w-full rounded-2xl border border-white/10 bg-slate-950 px-4 py-3 text-sm text-white outline-none"
          placeholder="https://github.com/username/project"
        />
        <button onClick={handleImport} disabled={loading} className="mt-5 inline-flex items-center gap-2 rounded-2xl bg-cyan-500 px-4 py-3 text-sm font-semibold text-white transition hover:bg-cyan-400 disabled:cursor-not-allowed disabled:opacity-60">
          {loading ? <FiLoader className="animate-spin" /> : <FiGithub />} 
          {loading ? 'Importing repository...' : 'Import Repository'}
        </button>

        {error ? <div className="mt-5 rounded-2xl border border-rose-500/20 bg-rose-500/10 p-4 text-sm text-rose-300">{error}</div> : null}
        {result ? (
          <div className="mt-5 rounded-2xl border border-emerald-500/20 bg-emerald-500/10 p-4 text-sm text-emerald-300">
            <div className="flex items-center gap-2">
              <FiCheckCircle />
              <span className="font-semibold">Repository imported successfully</span>
            </div>
            <p className="mt-2">Project ID: {result.project_id}</p>
            <p className="mt-1">Repository: {result.owner}/{result.repository}</p>
            <p className="mt-1">{result.message}</p>
          </div>
        ) : null}
      </motion.div>
    </div>
  );
}
