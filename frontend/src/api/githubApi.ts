import api from './client';

export interface GitHubImportResponse {
  status: string;
  project_id: string;
  repository: string;
  owner: string;
  message: string;
}

export interface ArchitectureAnalysisResponse {
  status: string;
  project_name: string;
  frameworks: string[];
  languages: Record<string, number>;
  folders: string[];
  entry_points: string[];
  api_endpoints: Array<{ method: string; path: string; file: string }>;
  database_files: string[];
  authentication: string[];
  configuration_files: string[];
  largest_files: Array<{ file: string; size: number }>;
  architecture_summary: string;
  dependency_graph: Array<{ source: string; target: string }>;
  import_graph: Array<{ source: string; target: string }>;
  module_graph: Array<{ source: string; target: string }>;
  call_graph: Array<{ source: string; target: string }>;
  api_graph: Array<{ source: string; target: string }>;
  graphs: Record<string, string>;
  mermaid_diagram: string;
  code_metrics: Record<string, number>;
  statistics: Record<string, number | string>;
  folder_tree: string;
}

export const importGitHubRepository = async (repositoryUrl: string) => {
  const { data } = await api.post<GitHubImportResponse>('/import/github', { repository_url: repositoryUrl });
  return data;
};

export const getProjectArchitecture = async (projectId: string) => {
  const { data } = await api.get<ArchitectureAnalysisResponse>(`/project/${projectId}/architecture`);
  return data;
};
