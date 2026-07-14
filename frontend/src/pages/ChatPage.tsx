import { useEffect, useMemo, useRef, useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { FiSend, FiCode, FiInfo } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import ChatMessage from '../components/ChatMessage';
import { chatWithProject, type ChatResponse, type ProjectRecord } from '../api/projectApi';
import { explainCode, type ExplainCodeResponse } from '../api/explainCodeApi';
import { useProjects } from '../hooks/useProjects';

interface ChatEntry {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  metadata?: ChatResponse;
}

export default function ChatPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const { projects } = useProjects();
  const [selectedProjectId, setSelectedProjectId] = useState('');
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState<ChatEntry[]>([]);
  const [loading, setLoading] = useState(false);
  const [explanation, setExplanation] = useState<ExplainCodeResponse | null>(null);
  const [selectedFunction, setSelectedFunction] = useState('greet');
  const [selectedCode, setSelectedCode] = useState(`def greet(name):\n    if not name:\n        return 'Hello'\n    return f'Hello {name}'\n`);
  const bottomRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    const params = new URLSearchParams(location.search);
    const projectId = params.get('projectId');
    if (projectId) {
      setSelectedProjectId(projectId);
    } else if (projects[0]) {
      setSelectedProjectId(projects[0].id);
    }
  }, [location.search, projects]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const projectOptions = useMemo(() => projects, [projects]);

  const handleExplain = async () => {
    if (!selectedProjectId) return;
    setLoading(true);
    try {
      const response = await explainCode(selectedProjectId, {
        function_name: selectedFunction,
        code: selectedCode,
      });
      setExplanation(response);
      setMessages((current) => [
        ...current,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          content: `Explanation for ${response.function_name}: ${response.explanation.purpose}`,
          metadata: undefined,
        },
      ]);
    } catch {
      setExplanation(null);
    } finally {
      setLoading(false);
    }
  };

  const handleSend = async () => {
    if (!selectedProjectId || !input.trim()) return;
    const nextUserMessage: ChatEntry = { id: crypto.randomUUID(), role: 'user', content: input.trim() };
    setMessages((current) => [...current, nextUserMessage]);
    setInput('');
    setLoading(true);
    try {
      const response = await chatWithProject({ project_id: selectedProjectId, question: nextUserMessage.content });
      setMessages((current) => [
        ...current,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          content: response.answer,
          metadata: response
        }
      ]);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          content: 'The backend could not answer this question right now. Please verify the project is indexed and the server is running.'
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex h-[78vh] flex-col">
      <PageHeader title="Chat" description="Query your indexed codebase with rich AI responses, citations, and code-aware formatting." />
      <div className="mb-4 flex flex-wrap items-center gap-3 rounded-3xl border border-white/10 bg-slate-900/70 p-4">
        <label className="text-sm text-slate-400">Project</label>
        <select
          className="rounded-2xl border border-white/10 bg-slate-950 px-3 py-2 text-sm text-white"
          value={selectedProjectId}
          onChange={(event) => setSelectedProjectId(event.target.value)}
        >
          {projectOptions.map((project) => (
            <option key={project.id} value={project.id}>{project.name}</option>
          ))}
        </select>
      </div>
      <div className="flex-1 overflow-hidden rounded-3xl border border-white/10 bg-slate-900/70 p-4 shadow-glow">
        <div className="flex h-full flex-col">
          <div className="mb-4 rounded-2xl border border-white/10 bg-slate-950/60 p-4">
            <div className="flex flex-wrap items-center gap-3">
              <div className="flex items-center gap-2 text-cyan-300">
                <FiCode size={16} />
                <span className="text-sm font-medium">Explain selected function</span>
              </div>
              <input value={selectedFunction} onChange={(event) => setSelectedFunction(event.target.value)} className="rounded-2xl border border-white/10 bg-slate-900 px-3 py-2 text-sm text-white outline-none" placeholder="Function name" />
              <button onClick={handleExplain} className="inline-flex items-center gap-2 rounded-2xl border border-cyan-500/30 bg-cyan-500/10 px-3 py-2 text-sm font-medium text-cyan-300 transition hover:bg-cyan-500/20">
                <FiInfo size={16} />
                Explain Code
              </button>
            </div>
            <textarea value={selectedCode} onChange={(event) => setSelectedCode(event.target.value)} className="mt-3 min-h-24 w-full rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 font-mono text-sm text-white outline-none" />
            {explanation ? (
              <div className="mt-3 rounded-2xl border border-cyan-500/20 bg-cyan-500/10 p-3 text-sm text-cyan-200">
                <div className="font-medium">{explanation.function_name}</div>
                <div className="mt-2 grid gap-2 md:grid-cols-2">
                  <div><span className="font-medium text-white">Purpose:</span> {explanation.explanation.purpose}</div>
                  <div><span className="font-medium text-white">Inputs:</span> {explanation.explanation.inputs}</div>
                  <div><span className="font-medium text-white">Outputs:</span> {explanation.explanation.outputs}</div>
                  <div><span className="font-medium text-white">Algorithm:</span> {explanation.explanation.algorithm}</div>
                  <div><span className="font-medium text-white">Time Complexity:</span> {explanation.explanation.time_complexity}</div>
                  <div><span className="font-medium text-white">Space Complexity:</span> {explanation.explanation.space_complexity}</div>
                  <div><span className="font-medium text-white">Possible Improvements:</span> {Array.isArray(explanation.explanation.possible_improvements) ? explanation.explanation.possible_improvements.join(' ') : explanation.explanation.possible_improvements}</div>
                  <div><span className="font-medium text-white">Dependencies:</span> {explanation.dependencies.join(', ') || 'None'}</div>
                </div>
              </div>
            ) : null}
          </div>
          <div className="flex-1 space-y-4 overflow-y-auto rounded-2xl bg-slate-950/50 p-4">
            {messages.length === 0 ? (
              <div className="rounded-2xl border border-dashed border-white/10 p-8 text-center text-sm text-slate-400">
                Ask a question about your codebase and the assistant will answer with grounded context.
              </div>
            ) : null}
            {messages.map((message) => (
              <ChatMessage key={message.id} role={message.role} content={message.content} metadata={message.metadata} />
            ))}
            {loading ? <div className="text-sm text-slate-400">Thinking…</div> : null}
            <div ref={bottomRef} />
          </div>
          <div className="mt-4 flex gap-3">
            <textarea
              rows={3}
              value={input}
              onChange={(event) => setInput(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === 'Enter' && !event.shiftKey) {
                  event.preventDefault();
                  handleSend();
                }
              }}
              className="flex-1 rounded-2xl border border-white/10 bg-slate-950 px-4 py-3 text-sm text-white outline-none ring-0"
              placeholder="Ask about architecture, APIs, modules, or implementation details…"
            />
            <button onClick={handleSend} className="rounded-2xl bg-cyan-500 px-4 py-3 text-white transition hover:bg-cyan-400">
              <FiSend size={18} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
