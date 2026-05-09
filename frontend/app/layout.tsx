import './globals.css';
import Link from 'next/link';
import type { ReactNode } from 'react';

export const metadata = { title: 'AutoTwin-R', description: 'Autonomous robotics digital twin benchmark' };

export default function RootLayout({ children }: { children: ReactNode }) {
  return <html lang="en"><body><nav className="nav"><div className="nav-inner"><Link href="/dashboard" style={{fontWeight:800,fontSize:20}}>AutoTwin-R</Link><div className="nav-links"><Link href="/dashboard">Dashboard</Link><Link href="/scenarios">Scenarios</Link><Link href="/benchmark">Benchmark</Link><Link href="/failures">Failures</Link><Link href="/digital-twin">Digital Twin</Link><Link href="/evidence">Evidence</Link></div></div></nav>{children}</body></html>;
}
