import api from './client';

export interface RefactoringResponse {
  status: string;
  project_id: string;
  request_text: string;
  improved_code: string;
  changes: Array<{ type: string; line: string }>;
  comparison: string;
  highlights: string[];
}

export const refactorCode = async (projectId: string, payload: { code: string; request_text: string }) => {
  const { data } = await api.post<RefactoringResponse>(`/projects/${projectId}/refactor`, payload);
  return data;
};
