import api from './client';

export interface CodeReviewResponse {
  project_id: string;
  summary: string;
  findings: Array<{ severity: string; title: string; details: string }>;
  recommendations: string[];
  metrics: Record<string, number>;
  status: string;
}

export const getProjectCodeReview = async (projectId: string) => {
  const { data } = await api.get<CodeReviewResponse>(`/project/${projectId}/review`);
  return data;
};

export interface DocumentationRequestPayload {
  documentation_types: string[];
  prompt: string;
}

export interface DocumentationResponse {
  status: string;
  project_id: string;
  documentation_types: string[];
  markdown: string;
  confidence: string;
  sources: Array<{ file: string; language: string; start_line: number; end_line: number }>;
}

export const generateDocumentation = async (projectId: string, payload: DocumentationRequestPayload) => {
  const { data } = await api.post<DocumentationResponse>(`/projects/${projectId}/documentation`, payload);
  return data;
};

export interface TestGenerationRequestPayload {
  file_path: string;
  framework: string;
  prompt: string;
}

export interface TestGenerationResponse {
  status: string;
  project_id: string;
  file_path: string;
  language: string;
  framework: string;
  code: string;
  confidence: string;
  sources: Array<{ file: string; language: string; start_line: number; end_line: number }>;
}

export const generateTests = async (projectId: string, payload: TestGenerationRequestPayload) => {
  const { data } = await api.post<TestGenerationResponse>(`/projects/${projectId}/tests`, payload);
  return data;
};
