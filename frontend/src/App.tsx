import { Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout';
import DashboardPage from './pages/DashboardPage';
import UploadPage from './pages/UploadPage';
import ProjectsPage from './pages/ProjectsPage';
import ChatPage from './pages/ChatPage';
import SettingsPage from './pages/SettingsPage';
import GitHubImportPage from './pages/GitHubImportPage';
import ArchitecturePage from './pages/ArchitecturePage';
import DocumentationPage from './pages/DocumentationPage';
import CodeReviewPage from './pages/CodeReviewPage';
import TestGeneratorPage from './pages/TestGeneratorPage';
import SecurityScanPage from './pages/SecurityScanPage';
import RepositorySummaryPage from './pages/RepositorySummaryPage';
import RefactoringPage from './pages/RefactoringPage';
import SearchPage from './pages/SearchPage';

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/upload" element={<UploadPage />} />
        <Route path="/import/github" element={<GitHubImportPage />} />
        <Route path="/projects" element={<ProjectsPage />} />
        <Route path="/chat" element={<ChatPage />} />
        <Route path="/settings" element={<SettingsPage />} />
        <Route path="/architecture" element={<ArchitecturePage />} />
        <Route path="/architecture/:projectId" element={<ArchitecturePage />} />
        <Route path="/documentation" element={<DocumentationPage />} />
        <Route path="/code-review" element={<CodeReviewPage />} />
        <Route path="/test-generator" element={<TestGeneratorPage />} />
        <Route path="/security-scan" element={<SecurityScanPage />} />
        <Route path="/repository-summary" element={<RepositorySummaryPage />} />
        <Route path="/refactoring" element={<RefactoringPage />} />
        <Route path="/search" element={<SearchPage />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  );
}

