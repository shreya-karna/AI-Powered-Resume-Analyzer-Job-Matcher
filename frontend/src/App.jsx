
import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  FiLayout as LayoutDashboard,
  FiFileText as FileText,
  FiTarget as Target,
  FiCpu as Brain,
  FiClock as History,
  FiBookOpen as BookOpen,
  FiSettings as Settings,
  FiBell as Bell,
  FiSearch as Search,
  FiMenu as Menu,
  FiX as X,
  FiStar as Sparkles,
} from "react-icons/fi";

import "./App.css";
import Dashboard from "./components/pages/Dashboard.jsx";
import ResumeAnalyzer from "./components/pages/ResumeAnalyzer.jsx";

const navigation = [
  { label: "Overview", icon: LayoutDashboard },
  { label: "Resume Analyzer", icon: FileText },
  { label: "Job Matching", icon: Target },
  { label: "Skill Analysis", icon: Brain },
  { label: "Resume History", icon: History },
  { label: "Learning Plan", icon: BookOpen },
];

function App() {
  const [activePage, setActivePage] = useState("Overview");
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="app-container">
      <AnimatePresence>
        {sidebarOpen && (
          <motion.div
            className="sidebar-overlay"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={() => setSidebarOpen(false)}
          />
        )}
      </AnimatePresence>

      
<aside className={`sidebar ${sidebarOpen ? "sidebar-open" : ""}`}>
  <div className="brand">
    <div className="brand-icon">
      <Sparkles size={21} />
    </div>
    <div>
      <h2>Careerly</h2>
      <span>CAREER INTELLIGENCE</span>
    </div>

    <button
      className="mobile-close"
      onClick={() => setSidebarOpen(false)}
      aria-label="Close navigation"
    >
      <X size={20} />
    </button>
  </div>

  <div className="nav-section">
    <p className="nav-heading">WORKSPACE</p>

    {navigation.map((item, index) => {
      const Icon = item.icon;
      const isActive = activePage === item.label;

      return (
        <motion.button
          key={item.label}
          className={`nav-item ${isActive ? "active" : ""}`}
          onClick={() => {
            setActivePage(item.label);
            setSidebarOpen(false);
          }}
          initial={{ opacity: 0, x: -12 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.08 * index }}
          whileHover={{ x: 4 }}
          whileTap={{ scale: 0.97 }}
        >
          <Icon size={19} />
          <span>{item.label}</span>

          {isActive && (
            <motion.div
              className="active-indicator"
              layoutId="activeIndicator"
            />
          )}
        </motion.button>
      );
    })}
  </div>

  <div className="sidebar-bottom">
    <button className="nav-item">
      <Settings size={19} />
      <span>Settings</span>
    </button>

    <div className="profile-card">
      <div className="profile-avatar">S</div>
      <div className="profile-info">
        <strong>Your Workspace</strong>
        <span>Personal account</span>
      </div>
    </div>
  </div>
</aside>


      <main className="main-content">
        <header className="topbar">
          <button
            className="menu-toggle"
            onClick={() => setSidebarOpen(true)}
            aria-label="Open navigation"
          >
            <Menu size={22} />
          </button>

          <div className="breadcrumb">
            <span>Workspace</span>
            <span className="breadcrumb-divider">/</span>
            <strong>{activePage}</strong>
          </div>

          <div className="topbar-actions">
            <button className="search-button" aria-label="Search">
              <Search size={19} />
            </button>
            <button className="notification-button" aria-label="Notifications">
              <Bell size={19} />
              <span />
            </button>
            <div className="topbar-avatar">S</div>
          </div>
        </header>

        <AnimatePresence mode="wait">
          <motion.section
            key={activePage}
            className="page-content"
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -8 }}
            transition={{ duration: 0.25 }}
          >
{activePage === "Overview" ? (
  <Dashboard />
) : activePage === "Resume Analyzer" ? (
  <ResumeAnalyzer />
) : (
  <div className="placeholder-area">
    <Sparkles size={30} />
    <h2>{activePage} is coming together.</h2>
    <p>We're building this section of Careerly next.</p>
  </div>
)}
          </motion.section>
        </AnimatePresence>
      </main>
    </div>
  );
}

export default App;
