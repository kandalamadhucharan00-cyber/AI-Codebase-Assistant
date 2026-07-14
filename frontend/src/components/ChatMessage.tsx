import { motion } from 'framer-motion';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { oneDark } from 'react-syntax-highlighter/dist/esm/styles/prism';
import { FiCpu, FiUser } from 'react-icons/fi';
import type { ChatResponse, SourceReference } from '../api/projectApi';
import type { Components } from 'react-markdown';

interface ChatMessageProps {
  role: 'user' | 'assistant';
  content: string;
  metadata?: ChatResponse;
}

function SourceBadge({ source }: { source: SourceReference }) {
  return (
    <div className="mt-3 rounded-2xl border border-white/10 bg-slate-800/70 px-3 py-2 text-xs text-slate-300">
      <div className="font-medium text-white">{source.file}</div>
      <div className="mt-1 text-slate-400">Lines {source.start_line}-{source.end_line} • {source.language}</div>
    </div>
  );
}

export default function ChatMessage({ role, content, metadata }: ChatMessageProps) {
  const isUser = role === 'user';

  return (
    <motion.div initial={{ opacity: 0, y: 16 }} animate={{ opacity: 1, y: 0 }} className={`flex gap-3 ${isUser ? 'justify-end' : 'justify-start'}`}>
      <div className={`flex max-w-[82%] flex-col rounded-3xl px-4 py-3 ${isUser ? 'bg-cyan-500/20 text-cyan-50' : 'border border-white/10 bg-slate-900/70 text-slate-100'}`}>
        <div className="mb-2 flex items-center gap-2 text-xs uppercase tracking-[0.25em] text-slate-400">
          {isUser ? <FiUser size={14} /> : <FiCpu size={14} />}
          {isUser ? 'You' : 'Assistant'}
        </div>
        {isUser ? (
          <div className="whitespace-pre-wrap text-sm leading-7">{content}</div>
        ) : (
          <div className="space-y-3 text-sm leading-7">
            <ReactMarkdown
              remarkPlugins={[remarkGfm]}
              components={{
                code: ({ inline, className, children, ...props }: any) => {
                  const match = /language-(\w+)/.exec(className || '');
                  const codeText = String(children).replace(/\n$/, '');
                  return !inline && match ? (
                    <SyntaxHighlighter style={oneDark as any} language={match[1]} PreTag="div" {...props}>
                      {codeText}
                    </SyntaxHighlighter>
                  ) : (
                    <code className="rounded bg-slate-800 px-1.5 py-0.5 text-cyan-300">{children}</code>
                  );
                }
              } as Components}
            >
              {content}
            </ReactMarkdown>
            {metadata ? (
              <div className="rounded-2xl border border-white/10 bg-slate-800/70 p-3 text-xs text-slate-300">
                <div className="flex flex-wrap gap-3">
                  <span className="rounded-full bg-emerald-500/10 px-2.5 py-1 text-emerald-300">Confidence: {metadata.confidence}</span>
                  <span className="rounded-full bg-cyan-500/10 px-2.5 py-1 text-cyan-300">Retrieved chunks: {metadata.retrieved_chunks}</span>
                </div>
                <div className="mt-3 space-y-2">
                  {metadata.sources.map((source) => (
                    <SourceBadge key={`${source.file}-${source.start_line}`} source={source} />
                  ))}
                </div>
              </div>
            ) : null}
          </div>
        )}
      </div>
    </motion.div>
  );
}
