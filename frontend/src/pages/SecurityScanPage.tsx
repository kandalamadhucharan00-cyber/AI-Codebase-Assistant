import { useEffect, useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { FiShield } from 'react-icons/fi';
import PageHeader from '../components/PageHeader';
import { useProjects } from '../hooks/useProjects';
import { runSecurityScan, type SecurityScanResponse } from '../api/securityScanApi';

const severityOrder = ['Critical', 'High', 'Medium', 'Low'];

export default function SecurityScanPage() {
  const { projects } = useProjects();
  const [result, setResult] = useState<SecurityScanResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    const activeProject = projects[0];
    if (!activeProject) return;
    const load = async () => {
      setLoading(true);
      setError('');
      try {
        const response = await runSecurityScan(activeProject.id);
        setResult(response);
      } catch (err: any) {
        setError(err?.response?.data?.detail || 'Security scan failed.');
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [projects]);

  const severityBreakdown = useMemo(() => {
    if (!result) return {} as Record<string, number>;
    return result.severity_breakdown;
  }, [result]);

  return (
    <div>
      <PageHeader title="Security Scanner" description="AI-driven repository review for injection, secret exposure, XSS, and other vulnerabilities." />
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
        <div className="flex items-center gap-3 text-cyan-300">
          <FiShield size={20} />
          <h3 className="text-xl font-semibold text-white">Security Report</h3>
        </div>

        {loading ? <div className="mt-4 text-sm text-slate-400">Scanning repository…</div> : null}
        {error ? <div className="mt-4 rounded-2xl border border-rose-500/20 bg-rose-500/10 p-3 text-sm text-rose-300">{error}</div> : null}

        {result ? (
          <>
            <div className="mt-6 grid gap-4 lg:grid-cols-2">
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="text-sm font-medium text-white">Summary</div>
                <p className="mt-2 text-sm leading-7 text-slate-400">{result.summary}</p>
                <div className="mt-4 text-sm text-slate-400">Files scanned: {result.files_scanned}</div>
                <div className="mt-1 text-sm text-slate-400">Confidence: {result.confidence}</div>
              </div>
              <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                <div className="text-sm font-medium text-white">Severity Breakdown</div>
                <div className="mt-3 space-y-2">
                  {severityOrder.map((level) => (
                    <div key={level} className="flex items-center justify-between rounded-xl border border-white/10 bg-slate-900/70 px-3 py-2 text-sm text-slate-300">
                      <span>{level}</span>
                      <span className="font-semibold text-white">{severityBreakdown[level] ?? 0}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            <div className="mt-6 space-y-3">
              {result.findings.map((finding, index) => (
                <div key={`${finding.category}-${index}`} className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <div className="text-sm font-semibold text-white">{finding.title}</div>
                      <div className="text-xs uppercase tracking-[0.25em] text-cyan-400">{finding.category}</div>
                    </div>
                    <span className={`rounded-full px-3 py-1 text-xs font-semibold ${finding.severity === 'Critical' ? 'bg-rose-500/20 text-rose-300' : finding.severity === 'High' ? 'bg-amber-500/20 text-amber-300' : finding.severity === 'Medium' ? 'bg-yellow-500/20 text-yellow-300' : 'bg-emerald-500/20 text-emerald-300'}`}>
                      {finding.severity}
                    </span>
                  </div>
                  <p className="mt-3 text-sm leading-7 text-slate-400">{finding.details}</p>
                  <div className="mt-3 rounded-xl border border-white/10 bg-slate-900/70 p-3 text-sm text-slate-300">
                    <div className="font-medium text-white">Suggested fix</div>
                    <p className="mt-1 text-slate-400">{finding.recommendation}</p>
                  </div>
                  <div className="mt-2 text-xs text-slate-500">File: {finding.file_path}</div>
                </div>
              ))}
            </div>

            <div className="mt-6 rounded-2xl border border-cyan-500/20 bg-cyan-500/10 p-4">
              <div className="text-sm font-medium text-cyan-300">Recommended actions</div>
              <ul className="mt-2 space-y-2 text-sm text-cyan-100">
                {result.recommendations.map((item) => (
                  <li key={item} className="rounded-xl border border-cyan-500/20 bg-slate-950/60 px-3 py-2">{item}</li>
                ))}
              </ul>
            </div>
          </>
        ) : null}
      </motion.div>
    </div>
  );
}
