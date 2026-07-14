import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import PageHeader from '../components/PageHeader';
import ProjectCard from '../components/ProjectCard';
import { indexProject, scanProject, type IndexingResponse, type ScanResponse } from '../api/projectApi';
import { useProjects } from '../hooks/useProjects';

export default function ProjectsPage() {
  const navigate = useNavigate();
  const { projects, loading, removeProject, upsertProject } = useProjects();
  const [busyId, setBusyId] = useState<string | null>(null);
  const [message, setMessage] = useState('');

  const handleReindex = async (projectId: string) => {
    setBusyId(projectId);
    setMessage('');
    try {
      const scanResponse: ScanResponse = await scanProject(projectId);
      const indexResponse: IndexingResponse = await indexProject(projectId);
      upsertProject({
        id: projectId,
        name: projects.find((item) => item.id === projectId)?.name || projectId,
        status: 'indexed',
        uploadedAt: projects.find((item) => item.id === projectId)?.uploadedAt || new Date().toISOString(),
        indexedAt: new Date().toISOString(),
        filesCount: scanResponse.supported_files,
        indexed: true
      });
      setMessage(`Indexed ${indexResponse.files_processed} files into ${indexResponse.collection}.`);
    } catch (error) {
      setMessage('Reindexing failed. Verify the backend is running and the project exists.');
    } finally {
      setBusyId(null);
    }
  };

  const handleDelete = (projectId: string) => {
    removeProject(projectId);
    setMessage('Project removed from the local workspace view.');
  };

  if (loading) {
    return <div className="rounded-3xl border border-white/10 bg-slate-900/70 p-8 text-slate-300">Loading projects…</div>;
  }

  return (
    <div>
      <PageHeader title="Projects" description="Inspect your uploaded projects, reindex them, or jump straight into code chat." />
      {message ? <div className="mb-4 rounded-2xl border border-cyan-500/20 bg-cyan-500/10 p-3 text-sm text-cyan-300">{message}</div> : null}
      <div className="grid gap-4 lg:grid-cols-2">
        {projects.map((project) => (
          <ProjectCard key={project.id} project={project} onDelete={handleDelete} onReindex={handleReindex} />
        ))}
      </div>
      {projects.length === 0 ? (
        <div className="mt-6 rounded-3xl border border-dashed border-white/10 bg-slate-900/60 p-10 text-center text-slate-400">
          No projects yet. Upload a ZIP to get started or open the dashboard to create the first workspace entry.
        </div>
      ) : null}
    </div>
  );
}
