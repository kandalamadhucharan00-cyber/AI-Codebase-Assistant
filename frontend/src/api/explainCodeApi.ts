import api from './client';

export interface ExplainCodeExplanation {
  purpose: string;
  inputs: string;
  outputs: string;
  algorithm: string;
  time_complexity: string;
  space_complexity: string;
  possible_improvements: string[];
}

export interface ExplainCodeResponse {
  status: string;
  project_id: string;
  function_name: string;
  code: string;
  explanation: ExplainCodeExplanation;
  dependencies: string[];
}

export const explainCode = async (projectId: string, payload: { function_name: string; code: string }) => {
  const { data } = await api.post<ExplainCodeResponse>(`/projects/${projectId}/explain-code`, payload);
  return data;
};
