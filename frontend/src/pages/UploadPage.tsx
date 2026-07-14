import { useState } from 'react';
import { motion } from 'framer-motion';
import { FiUploadCloud } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { uploadProject, type UploadResponse } from '../api/projectApi';
import { useProjects } from '../hooks/useProjects';
import type { ProjectRecord } from '../api/projectApi';

export default function UploadPage() {
  const { upsertProject } = useProjects();
  const [dragActive, setDragActive] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState<UploadResponse | null>(null);

  const handleFile = async (file: File | undefined) => {
    if (!file) return;
    setError('');
    setSuccess(null);
    setIsUploading(true);
    try {
      const response = await uploadProject(file);
      const project: ProjectRecord = {
        id: response.project_id,
        name: response.project_name,
        status: 'uploaded',
        uploadedAt: new Date().toISOString(),
        indexed: false
      };
      upsertProject(project);
      setSuccess(response);
    } catch (err: any) {
      const detail = err?.response?.data?.detail || err?.message || 'Upload failed.';
      setError(typeof detail === 'string' ? detail : 'Upload failed.');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div>
      <PageHeader title="Upload" description="Drop a production ZIP archive and begin indexing your codebase in minutes." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <label
          onDragOver={(event) => {
            event.preventDefault();
            setDragActive(true);
          }}
          onDragLeave={() => setDragActive(false)}
          onDrop={(event) => {
            event.preventDefault();
            setDragActive(false);
            handleFile(event.dataTransfer.files?.[0]);
          }}
          className={`flex cursor-pointer flex-col items-center justify-center rounded-3xl border-2 border-dashed px-8 py-16 text-center transition ${dragActive ? 'border-cyan-400 bg-cyan-500/10' : 'border-white/10 bg-slate-950/50'}`}
        >
          <input type="file" accept=".zip" className="hidden" onChange={(event) => handleFile(event.target.files?.[0])} />
          <FiUploadCloud size={42} className="text-cyan-400" />
          <h3 className="mt-4 text-xl font-semibold text-white">Drag and drop your ZIP archive</h3>
          <p className="mt-2 max-w-lg text-sm text-slate-400">Upload a software project bundle to extract, scan, and index the contents for AI-powered code search.</p>
          <div className="mt-6 rounded-full border border-white/10 bg-white/5 px-4 py-2 text-sm text-slate-300">.zip files only • up to 100 MB</div>
        </label>

        {isUploading ? (
          <div className="mt-6 rounded-2xl border border-cyan-500/20 bg-cyan-500/10 p-4 text-sm text-cyan-300">Uploading and preparing your project…</div>
        ) : null}
        {error ? <div className="mt-6 rounded-2xl border border-rose-500/20 bg-rose-500/10 p-4 text-sm text-rose-300">{error}</div> : null}
        {success ? (
          <div className="mt-6 rounded-2xl border border-emerald-500/20 bg-emerald-500/10 p-4 text-sm text-emerald-300">
            <p className="font-semibold">Upload successful</p>
            <p className="mt-2">Project ID: {success.project_id}</p>
            <p className="mt-1">{success.message}</p>
          </div>
        ) : null}
      </motion.div>
    </div>
  );
}
