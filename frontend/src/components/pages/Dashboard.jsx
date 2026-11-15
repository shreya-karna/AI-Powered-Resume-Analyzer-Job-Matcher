
import { motion } from "framer-motion";
import {
  FiFileText,
  FiTarget,
  FiAward,
  FiBookOpen,
  FiArrowUpRight,
  FiClock,
  FiUploadCloud,
} from "react-icons/fi";

const stats = [
  {
    title: "Resumes analyzed",
    value: "0",
    note: "Start with your first resume",
    icon: FiFileText,
    color: "sage",
  },
  {
    title: "Best match score",
    value: "0%",
    note: "No job matches yet",
    icon: FiTarget,
    color: "blue",
  },
  {
    title: "Skills identified",
    value: "0",
    note: "Waiting for resume analysis",
    icon: FiAward,
    color: "peach",
  },
  {
    title: "Learning topics",
    value: "0",
    note: "Your learning plan starts here",
    icon: FiBookOpen,
    color: "lavender",
  },
];

const activities = [
  {
    icon: FiUploadCloud,
    title: "Upload your first resume",
    description: "Let Careerly identify your skills and experience.",
  },
  {
    icon: FiTarget,
    title: "Find your job match",
    description: "Compare your resume against a job description.",
  },
  {
    icon: FiBookOpen,
    title: "Build your learning plan",
    description: "Discover skills that can improve your career prospects.",
  },
];

function Dashboard() {
  return (
    <div className="dashboard">
      <motion.section
        className="welcome-section"
        initial={{ opacity: 0, y: 18 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <div>
          <span className="welcome-label">A FRESH START</span>
          <h2>Your next opportunity begins here.</h2>
          <p>
            Understand your strengths, discover opportunities,
            and take the next step in your career.
          </p>
        </div>

        <div className="welcome-decoration">
          <FiAward size={54} />
        </div>
      </motion.section>

      <motion.div
        className="stats-grid"
        initial="hidden"
        animate="visible"
        variants={{
          hidden: {},
          visible: {
            transition: { staggerChildren: 0.12 },
          },
        }}
      >
        {stats.map((stat) => {
          const Icon = stat.icon;

          return (
            <motion.article
              className="stat-card"
              key={stat.title}
              variants={{
                hidden: { opacity: 0, y: 20 },
                visible: { opacity: 1, y: 0 },
              }}
              whileHover={{ y: -5 }}
              transition={{ duration: 0.3 }}
            >
              <div className="stat-top">
                <span>{stat.title}</span>
                <div className={`stat-icon ${stat.color}`}>
                  <Icon size={20} />
                </div>
              </div>

              <h3>{stat.value}</h3>
              <p>{stat.note}</p>
            </motion.article>
          );
        })}
      </motion.div>

      <div className="dashboard-bottom">
        <motion.section
          className="dashboard-panel"
          initial={{ opacity: 0, x: -15 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.35 }}
        >
          <div className="panel-heading">
            <div>
              <span className="panel-eyebrow">GETTING STARTED</span>
              <h3>Your career journey</h3>
            </div>
            <FiArrowUpRight size={20} />
          </div>

          <div className="journey-list">
            {activities.map((activity, index) => {
              const Icon = activity.icon;

              return (
                <motion.div
                  className="journey-item"
                  key={activity.title}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.5 + index * 0.12 }}
                >
                  <div className="journey-icon">
                    <Icon size={19} />
                  </div>

                  <div>
                    <h4>{activity.title}</h4>
                    <p>{activity.description}</p>
                  </div>
                </motion.div>
              );
            })}
          </div>
        </motion.section>

        <motion.section
          className="dashboard-panel activity-panel"
          initial={{ opacity: 0, x: 15 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.45 }}
        >
          <div className="panel-heading">
            <div>
              <span className="panel-eyebrow">YOUR WORKSPACE</span>
              <h3>Recent activity</h3>
            </div>
            <FiClock size={20} />
          </div>

          <div className="empty-activity">
            <div className="empty-icon">
              <FiClock size={25} />
            </div>
            <h4>Your story starts here</h4>
            <p>
              Your resume analyses and job matches will
              appear here as you use Careerly.
            </p>
          </div>
        </motion.section>
      </div>
    </div>
  );
}

export default Dashboard;
