import api from './client';

export interface UniversalSearchItem {
  id: string;
  file_path: string;
  snippet: string;
  score: number;
  search_type: string;
  start_line: number;
  end_line: number;
}

export interface UniversalSearchResponse {
  status: string;
  project_id: string;
  query: string;
  results: UniversalSearchItem[];
  counts: Record<string, number>;
}

export const searchProject = async (projectId: string, query: string, searchTypes: string[] = []) => {
  const { data } = await api.post<UniversalSearchResponse>(`/projects/${projectId}/search`, {
    project_id: projectId,
    query,
    search_types: searchTypes,
  });
  return data;
};
