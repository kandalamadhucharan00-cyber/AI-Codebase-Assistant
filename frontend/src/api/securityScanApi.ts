import api from './client';

export interface SecurityFinding {
  category: string;
  severity: string;
  title?: string;
  details?: string;
  file_path?: string;
  recommendation?: string;
}

export interface SecurityScanResponse {
  status: string;
  project_id: string;
  summary: string;
  findings: SecurityFinding[];
  severity_breakdown: Record<string, number>;
  recommendations: string[];
  files_scanned: number;
  confidence: string;
}

export const runSecurityScan = async (projectId: string) => {
  const { data } = await api.post<SecurityScanResponse>(`/projects/${projectId}/security-scan`, { prompt: 'Scan this repository for common vulnerabilities and provide fixes.' });
  return data;
};
