import Link from 'next/link';
import { ArrowRight, BookOpen, GitBranch, GithubIcon, Sparkles } from 'lucide-react';

export default function Home() {
  return (
    <div className="min-h-screen bg-[#0a0e27] text-white selection:bg-cyan-500/30">
      
      {/* Navigation */}
      <nav className="flex items-center justify-between px-6 py-4 border-b border-white/10 backdrop-blur-md sticky top-0 z-50">
        <div className="flex items-center gap-2">
          <Sparkles className="w-5 h-5 text-cyan-400" />
          <span className="text-xl font-bold bg-gradient-to-r from-cyan-400 to-purple-500 bg-clip-text text-transparent">
            DocPulse
          </span>
        </div>
        <div>
          <Link 
            href="/dashboard"
            className="flex items-center gap-2 bg-white/10 hover:bg-white/20 transition-colors px-4 py-2 rounded-lg font-medium text-sm"
          >
            <GithubIcon className="w-4 h-4" />
            Sign in with GitHub
          </Link>
        </div>
      </nav>

      {/* Hero Section */}
      <main className="flex flex-col items-center justify-center pt-32 pb-20 px-4 text-center">
        <div className="absolute top-0 inset-x-0 h-96 bg-gradient-to-b from-purple-900/20 to-transparent pointer-events-none" />
        
        <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight max-w-4xl leading-tight">
          Living Documentation,<br />
          <span className="bg-gradient-to-r from-cyan-400 via-purple-400 to-pink-500 bg-clip-text text-transparent">
            Always in Sync
          </span>
        </h1>
        
        <p className="mt-6 text-lg md:text-xl text-gray-400 max-w-2xl">
          Connect your GitHub repository in 1 click. Let DocPulse read your code and automatically update your README, API docs, and architecture diagrams on every push.
        </p>

        <div className="mt-10 flex items-center gap-4">
          <Link 
            href="/dashboard"
            className="flex items-center gap-2 bg-gradient-to-r from-cyan-500 to-purple-600 hover:from-cyan-400 hover:to-purple-500 text-white px-8 py-4 rounded-full font-bold transition-all hover:scale-105 shadow-[0_0_30px_rgba(6,182,212,0.5)]"
          >
            Connect Repository
            <ArrowRight className="w-5 h-5" />
          </Link>
        </div>
      </main>

      {/* Features Showcase */}
      <section className="py-20 px-6 max-w-6xl mx-auto">
        <div className="grid md:grid-cols-3 gap-8">
          
          <div className="bg-white/5 border border-white/10 p-8 rounded-2xl hover:bg-white/10 transition-colors">
            <div className="bg-cyan-500/20 w-12 h-12 rounded-lg flex items-center justify-center mb-6">
              <Sparkles className="w-6 h-6 text-cyan-400" />
            </div>
            <h3 className="text-xl font-bold mb-3">Smart Analysis</h3>
            <p className="text-gray-400 leading-relaxed">
              We parse your Python and JS/TS Abstract Syntax Trees to understand classes, functions, and imports deeply.
            </p>
          </div>

          <div className="bg-white/5 border border-white/10 p-8 rounded-2xl hover:bg-white/10 transition-colors">
            <div className="bg-purple-500/20 w-12 h-12 rounded-lg flex items-center justify-center mb-6">
              <BookOpen className="w-6 h-6 text-purple-400" />
            </div>
            <h3 className="text-xl font-bold mb-3">Auto-Generate Docs</h3>
            <p className="text-gray-400 leading-relaxed">
              Beautiful Markdown files, Mermaid.js architecture diagrams, and onboarding guides written instantly.
            </p>
          </div>

          <div className="bg-white/5 border border-white/10 p-8 rounded-2xl hover:bg-white/10 transition-colors">
            <div className="bg-pink-500/20 w-12 h-12 rounded-lg flex items-center justify-center mb-6">
              <GitBranch className="w-6 h-6 text-pink-400" />
            </div>
            <h3 className="text-xl font-bold mb-3">GitHub Zero-Config</h3>
            <p className="text-gray-400 leading-relaxed">
              Installs securely via GitHub App. Pushes doc updates back to your branch via Pull Requests or direct commits.
            </p>
          </div>

        </div>
      </section>

    </div>
  );
}
