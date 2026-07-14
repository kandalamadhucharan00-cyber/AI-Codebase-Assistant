import { motion } from 'framer-motion';
import PageHeader from '../components/PageHeader';

export default function SettingsPage() {
  return (
    <div>
      <PageHeader title="Settings" description="Tune your workspace experience and keep your AI assistant aligned with your workflow." />
      <div className="grid gap-4 lg:grid-cols-2">
        <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <h3 className="text-lg font-semibold text-white">Preferences</h3>
          <div className="mt-4 space-y-3 text-sm text-slate-400">
            <div className="flex items-center justify-between rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3">
              <span>Dark mode</span>
              <span className="text-cyan-300">Enabled</span>
            </div>
            <div className="flex items-center justify-between rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3">
              <span>Auto-scroll chat</span>
              <span className="text-cyan-300">Enabled</span>
            </div>
            <div className="flex items-center justify-between rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3">
              <span>Code syntax highlighting</span>
              <span className="text-cyan-300">Enabled</span>
            </div>
          </div>
        </motion.div>
        <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="rounded-3xl border border-white/10 bg-slate-900/70 p-6 shadow-glow">
          <h3 className="text-lg font-semibold text-white">Backend Integration</h3>
          <div className="mt-4 space-y-3 text-sm text-slate-400">
            <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
              <p className="font-medium text-white">Connected endpoints</p>
              <p className="mt-2">/upload, /scan, /index, /chat</p>
            </div>
            <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
              <p className="font-medium text-white">API base URL</p>
              <p className="mt-2">{import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'}</p>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  );
}
