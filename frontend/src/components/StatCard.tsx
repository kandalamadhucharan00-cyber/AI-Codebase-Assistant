import { motion } from 'framer-motion';
import type { ReactNode } from 'react';

interface StatCardProps {
  title: string;
  value: string | number;
  hint: string;
  icon: ReactNode;
}

export default function StatCard({ title, value, hint, icon }: StatCardProps) {
  return (
    <motion.div
      whileHover={{ y: -4, scale: 1.01 }}
      className="rounded-3xl border border-white/10 bg-slate-900/70 p-5 shadow-glow"
    >
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-slate-400">{title}</p>
          <p className="mt-2 text-3xl font-semibold text-white">{value}</p>
        </div>
        <div className="rounded-2xl bg-cyan-500/15 p-3 text-cyan-300">{icon}</div>
      </div>
      <p className="mt-4 text-sm text-slate-500">{hint}</p>
    </motion.div>
  );
}
