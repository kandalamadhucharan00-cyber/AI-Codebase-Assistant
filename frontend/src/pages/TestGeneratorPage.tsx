import { useEffect, useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { FiDownload, FiCode, FiStar } from 'react-icons/fi';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { oneDark } from 'react-syntax-highlighter/dist/esm/styles/prism';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { generateTests, type TestGenerationResponse } from '../api/reviewApi';
import { scanProject, type ScanResponse } from '../api/projectApi';

const frameworks = ['pytest', 'unittest', 'Jest', 'JUnit'];

const fallbackFiles = ['src/app.py', 'src/main.ts', 'src/utils.ts'];

export default function TestGeneratorPage() {
  const { projects } = useProjects();
  const [selectedFile, setSelectedFile] = useState(fallbackFiles[0]);
  const [framework, setFramework] = useState('pytest');
  const [prompt, setPrompt] = useState('Generate focused tests for edge cases and happy paths.');
  const [generatedCode, setGeneratedCode] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [availableFiles, setAvailableFiles] = useState<string[]>(fallbackFiles);
  const [detectedLanguage, setDetectedLanguage] = useState('Auto-detected');

  useEffect(() => {
    const activeProject = projects[0];
    if (!activeProject) {
      setAvailableFiles(fallbackFiles);
      setSelectedFile(fallbackFiles[0]);
      return;
    }

    const loadFiles = async () => {
      try {
        const response: ScanResponse = await scanProject(activeProject.id);
        const files = response.files?.map((item) => item.relative_path).filter(Boolean) ?? [];
        const nextFiles = files.length > 0 ? files : fallbackFiles;
        setAvailableFiles(nextFiles);
        setSelectedFile((current) => (nextFiles.includes(current) ? current : nextFiles[0]));
      } catch {
        setAvailableFiles(fallbackFiles);
        setSelectedFile(fallbackFiles[0]);
      }
    };

    loadFiles();
  }, [projects]);

  const handleGenerate = async () => {
    const activeProject = projects[0];
    if (!activeProject) {
      setError('Upload or import a project before generating tests.');
      return;
    }

    setLoading(true);
    setError('');
    try {
      const response: TestGenerationResponse = await generateTests(activeProject.id, {
        file_path: selectedFile,
        framework,
        prompt,
      });
      setGeneratedCode(response.code);
      setDetectedLanguage(response.language || 'Auto-detected');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Test generation failed.');
    } finally {
      setLoading(false);
    }
  };

  const handleExport = () => {
    const blob = new Blob([generatedCode || '# No generated tests available'], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${framework}-tests.${framework === 'Jest' ? 'js' : framework === 'JUnit' ? 'java' : 'py'}`;
    link.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div>
      <PageHeader title="Test Generator" description="Generate pytest, unittest, Jest, or JUnit tests for any source file using project-aware RAG context." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="grid gap-4 lg:grid-cols-[1.1fr_0.9fr]">
          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            <div className="flex items-center gap-2 text-cyan-300">
              <FiCode />
              <span className="font-medium">Source file</span>
            </div>
            <select value={selectedFile} onChange={(event) => setSelectedFile(event.target.value)} className="mt-3 w-full rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-sm text-white outline-none">
              {availableFiles.map((item) => (
                <option key={item} value={item}>{item}</option>
              ))}
            </select>
            <div className="mt-2 text-sm text-slate-400">Detected language: {detectedLanguage}</div>

            <div className="mt-4">
              <div className="text-sm font-medium text-white">Target framework</div>
              <div className="mt-2 flex flex-wrap gap-2">
                {frameworks.map((item) => (
                  <button key={item} onClick={() => setFramework(item)} className={`rounded-full border px-3 py-1 text-sm ${framework === item ? 'border-cyan-400 bg-cyan-500/15 text-cyan-300' : 'border-white/10 bg-slate-900 text-slate-400'}`}>
                    {item}
                  </button>
                ))}
              </div>
            </div>

            <textarea value={prompt} onChange={(event) => setPrompt(event.target.value)} className="mt-4 min-h-24 w-full rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-sm text-white outline-none" />

            <div className="mt-4 flex gap-2">
              <button onClick={handleGenerate} disabled={loading} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20 disabled:cursor-not-allowed disabled:opacity-60">
                <FiStar size={16} />
                {loading ? 'Generating…' : 'Generate Tests'}
              </button>
              <button onClick={handleExport} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20">
                <FiDownload size={16} />
                Download
              </button>
            </div>
          </div>

          <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
            {error ? <div className="rounded-2xl border border-rose-500/20 bg-rose-500/10 p-3 text-sm text-rose-300">{error}</div> : null}
            {generatedCode ? (
              <SyntaxHighlighter language={framework === 'Jest' ? 'javascript' : framework === 'JUnit' ? 'java' : framework === 'unittest' ? 'python' : 'python'} style={oneDark} showLineNumbers className="max-h-[540px] overflow-auto rounded-2xl">
                {generatedCode}
              </SyntaxHighlighter>
            ) : (
              <div className="rounded-2xl border border-dashed border-white/10 p-6 text-sm text-slate-400">Select a source file, pick a framework, and generate tests grounded in the existing RAG context.</div>
            )}
          </div>
        </div>
      </motion.div>
    </div>
  );
}
