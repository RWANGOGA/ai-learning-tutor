"use client";
import React, { useState, useEffect } from 'react';
import { Menu, X, LayoutDashboard, BookOpen, GraduationCap, LogOut, ChevronRight, Languages, Calculator } from 'lucide-react';
import { useRouter } from 'next/navigation';

export default function DashboardPage() {
  const [userData, setUserData] = useState({ username: '', points: 0, level: '', initials: 'ST' });
  const [loading, setLoading] = useState(true);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const [showSubjectModal, setShowSubjectModal] = useState(false);
  const router = useRouter();

  useEffect(() => {
    const fetchProfile = async () => {
      const token = localStorage.getItem('access');
      if (!token) {
        router.push('/');
        return;
      }

      try {
        const res = await fetch('http://localhost:8001/api/profile/', {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        if (res.ok) {
          const data = await res.json();
          setUserData(data);
        } else {
          router.push('/');
        }
      } catch (err) {
        console.error("Failed to fetch profile");
      } finally {
        setLoading(false);
      }
    };
    fetchProfile();
  }, [router]);

  const handleLogout = () => {
    localStorage.removeItem('access');
    router.push('/');
  };

  if (loading) {
    return (
      <div className="h-screen flex items-center justify-center bg-blue-900">
        <div className="text-white font-black text-2xl animate-pulse tracking-widest">LOADING TUTOR...</div>
      </div>
    );
  }

  return (
    <div className="flex h-screen bg-slate-50 overflow-hidden relative">
      
      {/* Mobile Sidebar Overlay */}
      {isMobileMenuOpen && (
        <div className="fixed inset-0 z-50 lg:hidden">
          <div className="fixed inset-0 bg-blue-900/60 backdrop-blur-sm" onClick={() => setIsMobileMenuOpen(false)}></div>
          <aside className="relative w-72 bg-blue-900 h-full p-6 text-white shadow-2xl animate-in slide-in-from-left">
             <button onClick={() => setIsMobileMenuOpen(false)} className="absolute right-4 top-4 text-blue-200"><X size={28}/></button>
             <div className="text-2xl font-black mb-10 border-b border-blue-800 pb-4">AI TUTOR</div>
             <nav className="space-y-4">
               <button className="w-full flex items-center gap-4 p-3 rounded-xl bg-orange-500 font-bold text-white uppercase text-sm tracking-widest"><LayoutDashboard size={20}/> Overview</button>
               <button className="w-full flex items-center gap-4 p-3 rounded-xl hover:bg-blue-800 font-bold text-blue-200 uppercase text-sm tracking-widest"><BookOpen size={20}/> My Lessons</button>
             </nav>
          </aside>
        </div>
      )}

      {/* Sidebar - Desktop (Royal Blue) */}
      <aside className="hidden lg:flex w-72 bg-blue-900 text-white flex-col shadow-2xl">
        <div className="p-8 text-2xl font-black border-b border-blue-800 tracking-tighter">AI TUTOR</div>
        <nav className="flex-1 p-6 space-y-3">
          <button className="w-full flex items-center gap-4 px-4 py-3 rounded-xl bg-orange-500 text-white shadow-lg font-bold uppercase text-xs tracking-widest">
            <LayoutDashboard size={20}/> Overview
          </button>
          <button className="w-full flex items-center gap-4 px-4 py-3 rounded-xl text-blue-200 hover:bg-blue-800 transition font-bold uppercase text-xs tracking-widest">
            <BookOpen size={20}/> My Lessons
          </button>
          <button className="w-full flex items-center gap-4 px-4 py-3 rounded-xl text-blue-200 hover:bg-blue-800 transition font-bold uppercase text-xs tracking-widest">
            <GraduationCap size={20}/> Practice Tests
          </button>
        </nav>
        <div className="p-6 border-t border-blue-800">
          <button onClick={handleLogout} className="flex items-center gap-3 text-blue-300 hover:text-white font-bold transition uppercase text-xs tracking-widest">
            <LogOut size={20}/> Logout
          </button>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 flex flex-col h-full overflow-y-auto">
        {/* Header */}
        <header className="h-20 bg-white border-b border-slate-200 flex items-center justify-between px-6 lg:px-10 sticky top-0 z-40">
          <div className="flex items-center gap-4">
            <button className="lg:hidden text-blue-900" onClick={() => setIsMobileMenuOpen(true)}>
              <Menu size={28} />
            </button>
            <h1 className="text-xl lg:text-2xl font-black text-blue-900 uppercase">Jambo, {userData.username}!</h1>
          </div>
          
          <div className="flex items-center gap-4">
             <div className="hidden sm:text-right sm:block">
                <p className="text-[10px] text-slate-400 font-black uppercase tracking-widest">Current Level</p>
                <p className="text-sm font-bold text-blue-900">{userData.level}</p>
             </div>
             <div className="w-12 h-12 bg-orange-500 rounded-full flex items-center justify-center text-white font-black shadow-lg shadow-orange-200 border-2 border-white">
               {userData.initials}
             </div>
          </div>
        </header>

        {/* Dashboard Content */}
        <div className="p-6 lg:p-10 space-y-8 max-w-7xl mx-auto w-full">
          
          {/* Banner Card */}
          <div className="bg-white p-8 lg:p-12 rounded-[2.5rem] shadow-sm border border-slate-100 flex flex-col md:flex-row justify-between items-center gap-8 relative overflow-hidden group">
            <div className="z-10">
              <h2 className="text-3xl lg:text-4xl font-black text-blue-900 mb-3 leading-tight">Your Progress</h2>
              <p className="text-slate-500 font-medium text-lg flex items-center gap-2">
                You have collected <span className="text-orange-600 font-black text-3xl">{userData.points} XP</span>
              </p>
            </div>
            <button 
              onClick={() => setShowSubjectModal(true)}
              className="z-10 w-full md:w-auto bg-orange-500 hover:bg-orange-600 text-white px-12 py-5 rounded-2xl font-black shadow-xl shadow-orange-200 transition-all transform hover:scale-105 active:scale-95 uppercase tracking-widest"
            >
              Start Diagnostic Test
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="bg-white p-8 rounded-[2.5rem] shadow-sm border-t-8 border-blue-900 group hover:shadow-xl transition-all">
              <div className="flex justify-between items-start mb-4">
                <h3 className="text-xl font-black text-blue-900 uppercase tracking-tight">Mathematics</h3>
                <Calculator className="text-blue-900" size={24}/>
              </div>
              <p className="text-slate-500 font-medium">Next Topic: Fractions & Ratios</p>
              <div className="mt-8 flex items-center justify-between text-xs font-black text-blue-900 uppercase">
                 <span>Progress</span>
                 <span>45%</span>
              </div>
              <div className="mt-2 w-full bg-slate-100 h-3 rounded-full overflow-hidden">
                <div className="bg-blue-600 h-full w-[45%] rounded-full"></div>
              </div>
            </div>

            <div className="bg-white p-8 rounded-[2.5rem] shadow-sm border-t-8 border-orange-500 group hover:shadow-xl transition-all">
              <div className="flex justify-between items-start mb-4">
                <h3 className="text-xl font-black text-blue-900 uppercase tracking-tight">Language Skills</h3>
                <Languages className="text-orange-500" size={24}/>
              </div>
              <p className="text-slate-500 font-medium">Active Languages: English / Luganda</p>
              <button className="mt-8 flex items-center gap-2 text-orange-600 font-black uppercase text-xs tracking-widest hover:gap-4 transition-all">
                Change Language <ChevronRight size={16}/>
              </button>
            </div>
          </div>
        </div>
      </main>

      {/* SUBJECT SELECTION MODAL */}
      {showSubjectModal && (
        <div className="fixed inset-0 z-[60] flex items-center justify-center p-4">
          <div className="fixed inset-0 bg-blue-900/80 backdrop-blur-md" onClick={() => setShowSubjectModal(false)}></div>
          <div className="bg-white w-full max-w-lg rounded-[3rem] p-8 lg:p-12 shadow-2xl relative animate-in zoom-in-95 duration-200">
            <h2 className="text-3xl font-black text-blue-900 mb-2 uppercase text-center">Select Subject</h2>
            <p className="text-center text-slate-500 font-medium mb-10 text-sm">Which topic should we analyze today?</p>
            
            <div className="space-y-4">
              <button className="w-full flex items-center justify-between p-6 bg-slate-50 hover:bg-blue-50 border-2 border-slate-100 hover:border-blue-200 rounded-3xl transition-all group">
                <div className="flex items-center gap-4">
                  <div className="p-3 bg-blue-900 text-white rounded-2xl"><Calculator size={24}/></div>
                  <span className="text-xl font-black text-blue-900 uppercase">Mathematics</span>
                </div>
                <ChevronRight className="text-slate-300 group-hover:text-blue-900 transition-all"/>
              </button>

              <button className="w-full flex items-center justify-between p-6 bg-slate-50 hover:bg-orange-50 border-2 border-slate-100 hover:border-orange-200 rounded-3xl transition-all group">
                <div className="flex items-center gap-4">
                  <div className="p-3 bg-orange-500 text-white rounded-2xl"><Languages size={24}/></div>
                  <span className="text-xl font-black text-blue-900 uppercase">English Skills</span>
                </div>
                <ChevronRight className="text-slate-300 group-hover:text-orange-500 transition-all"/>
              </button>
            </div>

            <button onClick={() => setShowSubjectModal(false)} className="mt-8 w-full text-slate-400 font-bold uppercase text-xs tracking-widest">Cancel</button>
          </div>
        </div>
      )}
    </div>
  );
}