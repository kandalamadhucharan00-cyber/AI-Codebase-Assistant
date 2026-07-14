import { useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { FiBookOpen, FiDownload, FiFileText, FiLayers, FiStar } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { generateDocumentation, type DocumentationResponse } from '../api/reviewApi';

const documentationOptions = ['README', 'API', 'Folder', 'Class', 'Function', 'Architecture'];

export default function DocumentationPage() {
  const { projects } = useProjects();
  const [selectedTypes, setSelectedTypes] = useState<string[]>(['README', 'Architecture']);
  const [prompt, setPrompt] = useState('Generate polished developer documentation grounded in the uploaded project.');
  const [markdown, setMarkdown] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const defaultMarkdown = useMemo(() => {
    const projectNames = projects.length > 0 ? projects.map((project) => `- ${project.name}`).join('\n') : '- No projects have been imported yet.';
    return `# AI Codebase Assistant Documentation

## Overview
This workspace is designed to ingest codebases, index them into a vector store, and let developers interact with their repositories through a chat interface.

## Supported Workflow
1. Upload a ZIP archive or import a public GitHub repository.
2. Scan and index the repository content.
3. Ask questions, inspect architecture, and review documentation.

## Current Workspace Projects
${projectNames}
`;
  }, [projects]);

  const handleToggleType = (value: string) => {
    setSelectedTypes((current) => current.includes(value) ? current.filter((item) => item !== value) : [...current, value]);
  };

  const handleGenerate = async () => {
    const activeProject = projects[0];
    if (!activeProject) {
      setError('Upload or import a project before generating documentation.');
      return;
    }

    setLoading(true);
    setError('');
    try {
      const response: DocumentationResponse = await generateDocumentation(activeProject.id, {
        documentation_types: selectedTypes,
        prompt,
      });
      setMarkdown(response.markdown);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Documentation generation failed.');
      setMarkdown(defaultMarkdown);
    } finally {
      setLoading(false);
    }
  };

  const handleExport = () => {
    const content = markdown || defaultMarkdown;
    const blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'generated-documentation.md';
    link.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div>
      <PageHeader title="Documentation" description="Generate and export AI-powered markdown for README, APIs, folders, classes, functions, and architecture." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3 text-cyan-300">
            <FiBookOpen size={22} />
            <div>
              <h3 className="text-xl font-semibold text-white">AI Documentation Generator</h3>
              <p className="text-sm text-slate-400">Reuses the existing RAG retriever and Gemini-backed pipeline for grounded documentation.</p>
            </div>
          </div>
          <div className="flex gap-2">
            <button onClick={handleGenerate} disabled={loading} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20 disabled:cursor-not-allowed disabled:opacity-60">
              <FiStar size={16} />
              {loading ? 'Generating…' : 'Generate Docs'}
            </button>
            <button onClick={handleExport} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20">
              <FiDownload size={16} />
              Export Markdown
            </button>
          </div>
        </div>

        <div className="mt-6 grid gap-4 lg:grid-cols-3">
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <div className="flex items-center gap-2 text-sm font-medium text-white">
              <FiFileText />
              Document types
            </div>
            <div className="mt-3 flex flex-wrap gap-2">
              {documentationOptions.map((option) => {
                const active = selectedTypes.includes(option);
                return (
                  <button key={option} onClick={() => handleToggleType(option)} className={`rounded-full border px-3 py-1 text-sm ${active ? 'border-cyan-400 bg-cyan-500/15 text-cyan-300' : 'border-white/10 bg-slate-900 text-slate-400'}`}>
                    {option}
                  </button>
                );
              })}
            </div>
          </div>
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4 lg:col-span-2">
            <div className="flex items-center gap-2 text-sm font-medium text-white">
              <FiLayers />
              Generation instructions
            </div>
            <textarea value={prompt} onChange={(event) => setPrompt(event.target.value)} className="mt-3 min-h-24 w-full rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-sm text-white outline-none" />
          </div>
        </div>

        {error ? <div className="mt-6 rounded-2xl border border-rose-500/20 bg-rose-500/10 p-4 text-sm text-rose-300">{error}</div> : null}

        <pre className="mt-6 whitespace-pre-wrap rounded-2xl border border-white/10 bg-slate-950/70 p-4 text-sm leading-7 text-slate-300">{markdown || defaultMarkdown}</pre>
      </motion.div>
    </div>
  );
}
