import api from './client';

export interface RepositorySummaryResponse {
  status: string;
  project_id: string;
  project_name: string;
  project_purpose: string;
  folder_structure: string[];
  technologies: string[];
  frameworks: string[];
  database: string[];
  authentication: string[];
  api_endpoints: Array<{ method: string; path: string; file: string }>;
  main_classes: string[];
  main_functions: string[];
  overall_architecture: string;
  markdown: string;
}

export const getRepositorySummary = async (projectId: string) => {
  const { data } = await api.get<RepositorySummaryResponse>(`/project/${projectId}/summary`);
  return data;
};
