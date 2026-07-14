import { useEffect, useState } from 'react';
import { getProjects, saveProjects, type ProjectRecord } from '../api/projectApi';

export const useProjects = () => {
  const [projects, setProjects] = useState<ProjectRecord[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadProjects = async () => {
      try {
        const stored = await getProjects();
        setProjects(stored);
      } finally {
        setLoading(false);
      }
    };

    loadProjects();
  }, []);

  const upsertProject = (project: ProjectRecord) => {
    setProjects((current) => {
      const next = [project, ...current.filter((item) => item.id !== project.id)];
      saveProjects(next);
      return next;
    });
  };

  const removeProject = (projectId: string) => {
    setProjects((current) => {
      const next = current.filter((item) => item.id !== projectId);
      saveProjects(next);
      return next;
    });
  };

  return { projects, loading, upsertProject, removeProject, setProjects };
};
