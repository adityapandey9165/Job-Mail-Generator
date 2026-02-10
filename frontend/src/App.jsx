import { useState } from 'react';
import axios from 'axios';
import { Mail, Link as LinkIcon, Loader2, Sparkles } from 'lucide-react';

export default function App() {
  const [url, setUrl] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const generate = async () => {
    setLoading(true);
    try {
      const res = await axios.post('http://localhost:5000/api/generate-email', { url });
      setResult(res.data);
    } catch (err) {
      alert("Error connecting to backend!");
    }
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col items-center py-12 px-4">
      <div className="max-w-2xl w-full space-y-8">
        <header className="text-center">
          <h1 className="text-4xl font-extrabold text-slate-900 flex items-center justify-center gap-2">
            <Sparkles className="text-blue-600" /> JobMail AI
          </h1>
          <p className="mt-2 text-slate-600">Hyper-personalized cold emails using RAG & Llama 3.3</p>
        </header>

        <div className="bg-white p-6 rounded-xl shadow-md space-y-4">
          <div className="relative">
            <LinkIcon className="absolute left-3 top-3.5 text-slate-400 h-5 w-5" />
            <input 
              className="w-full pl-10 pr-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              placeholder="Paste LinkedIn or Indeed Job URL"
              onChange={(e) => setUrl(e.target.value)}
            />
          </div>
          <button 
            disabled={loading}
            onClick={generate}
            className="w-full bg-blue-600 hover:bg-blue-700 text-white font-semibold py-3 rounded-lg transition flex items-center justify-center gap-2"
          >
            {loading ? <Loader2 className="animate-spin" /> : <Mail h-5 w-5 />}
            {loading ? "Analyzing Job..." : "Generate Cold Email"}
          </button>
        </div>

        {result && (
          <div className="bg-white p-6 rounded-xl shadow-lg border-t-4 border-blue-600 animate-in fade-in slide-in-from-bottom-4">
            <h2 className="text-lg font-bold text-slate-800 mb-2">Role: {result.role}</h2>
            <div className="bg-slate-50 p-4 rounded-lg text-slate-700 whitespace-pre-wrap text-sm leading-relaxed">
              {result.email}
            </div>
            <button 
              onClick={() => navigator.clipboard.writeText(result.email)}
              className="mt-4 text-sm text-blue-600 font-medium hover:underline"
            >
              Copy to Clipboard
            </button>
          </div>
        )}
      </div>
    </div>
  );
}