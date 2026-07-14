import api from './client';

export interface ProjectRecord {
  id: string;
  name: string;
  status: string;
  uploadedAt: string;
  indexedAt?: string;
  filesCount?: number;
  indexed?: boolean;
}

export interface UploadResponse {
  status: string;
  project_id: string;
  project_name: string;
  message: string;
}

export interface ScanResponse {
  status: string;
  project_id: string;
  total_folders_scanned: number;
  total_files: number;
  supported_files: number;
  ignored_files: number;
  largest_file?: {
    file_name: string;
    relative_path: string;
    size: number;
  };
  average_file_size: number;
  language_distribution: Record<string, number>;
  files?: Array<{
    project_id: string;
    file_name: string;
    relative_path: string;
    absolute_path: string;
    extension: string;
    language: string;
    size: number;
    number_of_lines: number;
    last_modified: number;
    content: string;
  }>;
}

export interface IndexingResponse {
  status: string;
  project_id: string;
  files_processed: number;
  chunks_created: number;
  embeddings_generated: number;
  stored_in_vector_db: number;
  collection: string;
}

export interface ChatRequestPayload {
  project_id: string;
  question: string;
}

export interface SourceReference {
  file: string;
  language: string;
  start_line: number;
  end_line: number;
}

export interface ChatResponse {
  status: string;
  answer: string;
  sources: SourceReference[];
  retrieved_chunks: number;
  confidence: string;
}

export const uploadProject = async (file: File) => {
  const formData = new FormData();
  formData.append('file', file, file.name);
  const { data } = await api.post<UploadResponse>('/upload', formData);
  return data;
};

export const scanProject = async (projectId: string) => {
  const { data } = await api.post<ScanResponse>(`/scan/${projectId}`);
  return data;
};

export const indexProject = async (projectId: string) => {
  const { data } = await api.post<IndexingResponse>(`/index/${projectId}`);
  return data;
};

export const chatWithProject = async (payload: ChatRequestPayload) => {
  const { data } = await api.post<ChatResponse>('/chat', payload);
  return data;
};

export const getProjects = async (): Promise<ProjectRecord[]> => {
  const storageKey = 'ai-codebase-projects';
  const raw = localStorage.getItem(storageKey);
  if (!raw) {
    return [];
  }
  return JSON.parse(raw) as ProjectRecord[];
};

export const saveProjects = (projects: ProjectRecord[]) => {
  localStorage.setItem('ai-codebase-projects', JSON.stringify(projects));
};
