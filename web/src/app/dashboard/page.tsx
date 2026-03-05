import { Book, Code, Settings, Plus } from 'lucide-react';

export default function Dashboard() {
  // In a real app, fetch these from FastAPI
  const repos = [
    { name: "shibammandal/docpulse", status: "Active", lastSync: "2 hours ago" },
    { name: "shibammandal/ai-engine", status: "Active", lastSync: "1 day ago" },
  ];

  return (
    <div className="min-h-screen bg-[#0a0e27] text-white">
      <nav className="border-b border-white/10 px-6 py-4 flex items-center justify-between">
        <h1 className="text-xl font-bold bg-gradient-to-r from-cyan-400 to-purple-500 bg-clip-text text-transparent">
          DocPulse Dashboard
        </h1>
        <div className="flex items-center gap-4">
          <img src="https://github.com/shibammandal.png" alt="Avatar" className="w-8 h-8 rounded-full border border-white/20" />
        </div>
      </nav>

      <main className="max-w-6xl mx-auto py-10 px-6">
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-3xl font-bold">Your Repositories</h2>
          <button className="flex items-center gap-2 bg-white/10 hover:bg-white/20 transition px-4 py-2 rounded-lg font-medium">
            <Plus className="w-4 h-4" />
            Install on GitHub
          </button>
        </div>

        <div className="grid md:grid-cols-2 gap-6">
          {repos.map((repo) => (
            <div key={repo.name} className="bg-white/5 border border-white/10 p-6 rounded-xl hover:border-cyan-500/50 transition-colors group">
              <div className="flex justify-between items-start mb-4">
                <div className="flex items-center gap-3">
                  <Book className="text-cyan-400" />
                  <h3 className="text-lg font-semibold">{repo.name}</h3>
                </div>
                <span className="bg-green-500/20 text-green-400 text-xs px-2 py-1 rounded-full font-medium border border-green-500/20">
                  {repo.status}
                </span>
              </div>
              
              <p className="text-gray-400 text-sm mb-6">Last sync: {repo.lastSync}</p>
              
              <div className="flex gap-4 border-t border-white/5 pt-4">
                <button className="text-sm text-gray-300 hover:text-white flex items-center gap-1 transition">
                  <Code className="w-4 h-4" /> View Docs
                </button>
                <button className="text-sm text-gray-300 hover:text-white flex items-center gap-1 transition">
                  <Settings className="w-4 h-4" /> Config
                </button>
              </div>
            </div>
          ))}

          {/* Empty State / Ad */}
          <div className="border-2 border-dashed border-white/10 rounded-xl p-6 flex flex-col items-center justify-center text-center text-gray-400 hover:border-white/20 transition-colors">
            <Plus className="w-8 h-8 mb-2 text-gray-500" />
            <p>Connect more repositories from GitHub App settings</p>
          </div>
        </div>
      </main>
    </div>
  );
}
