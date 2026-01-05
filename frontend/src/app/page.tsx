"use client";
import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { Loader2 } from 'lucide-react'; // For a professional loading spinner

export default function LoginPage() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const router = useRouter();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8001/api/token/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password }),
      });

      if (response.ok) {
        const data = await response.json();
        // Store both tokens so the user stays logged in
        localStorage.setItem('access', data.access);
        localStorage.setItem('refresh', data.refresh);
        
        // Success! Direct them straight to their royal blue dashboard
        router.push('/dashboard'); 
      } else {
        alert("Login failed. Check your Django superuser credentials.");
      }
    } catch (error) {
      alert("Error: Ensure Django is running on port 8001 and your database is unlocked!");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-50 p-4">
      <div className="bg-white p-8 lg:p-12 rounded-[2.5rem] shadow-2xl w-full max-w-md border-t-[12px] border-blue-900">
        <div className="text-center mb-10">
          <div className="inline-block p-4 bg-blue-50 rounded-full mb-4">
            <h1 className="text-4xl font-black text-blue-900 tracking-tighter">AI Tutor</h1>
          </div>
          <p className="text-slate-500 font-bold uppercase text-xs tracking-widest">
            Personalized Learning for Uganda
          </p>
        </div>
        
        <form onSubmit={handleLogin} className="space-y-5">
          <div>
            <label className="block text-xs font-black text-blue-900 mb-2 ml-1 uppercase">Username</label>
            <input 
              type="text" 
              placeholder="Enter your username"
              required
              className="w-full px-5 py-4 bg-slate-50 border-2 border-slate-100 rounded-2xl focus:border-blue-600 focus:bg-white outline-none text-slate-900 transition-all font-medium"
              onChange={(e) => setUsername(e.target.value)}
            />
          </div>

          <div>
            <label className="block text-xs font-black text-blue-900 mb-2 ml-1 uppercase">Password</label>
            <input 
              type="password" 
              placeholder="••••••••"
              required
              className="w-full px-5 py-4 bg-slate-50 border-2 border-slate-100 rounded-2xl focus:border-blue-600 focus:bg-white outline-none text-slate-900 transition-all font-medium"
              onChange={(e) => setPassword(e.target.value)}
            />
          </div>

          <button 
            type="submit"
            disabled={isLoading}
            className="w-full py-5 bg-orange-500 hover:bg-orange-600 disabled:bg-orange-300 text-white font-black rounded-2xl transition-all shadow-xl shadow-orange-100 uppercase tracking-widest flex items-center justify-center gap-2 mt-4"
          >
            {isLoading ? (
              <Loader2 className="animate-spin" size={20} />
            ) : (
              "Sign In to Dashboard"
            )}
          </button>
        </form>
        
        <div className="mt-8 text-center">
          <p className="text-slate-400 text-sm font-medium">
            Contact your administrator if you cannot access your account.
          </p>
        </div>
      </div>
    </div>
  );
}