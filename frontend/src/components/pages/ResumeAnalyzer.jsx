
import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  FiUploadCloud,
  FiFileText,
  FiCheckCircle,
  FiX,
  FiShield,
} from "react-icons/fi";
import axios from "axios";

function ResumeAnalyzer() {
  const [file, setFile] = useState(null);
  const [dragging, setDragging] = useState(false);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleFile = (selectedFile) => {
    if (!selectedFile) return;

    const validType = [
      "application/pdf",
      "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ];

    if (!validType.includes(selectedFile.type)) {
      setError("Please upload a PDF or DOCX file.");
      return;
    }

    if (selectedFile.size > 5 * 1024 * 1024) {
      setError("File size must be less than 5 MB.");
      return;
    }

    setError("");
    setResult(null);
    setFile(selectedFile);
  };

  const analyzeResume = async () => {
    if (!file) return;

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/resume/upload",
        formData
      );

      setResult(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Unable to analyze your resume. Please check that the backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="resume-page">
      <motion.div
        className="resume-heading"
        initial={{ opacity: 0, y: 15 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <span className="panel-eyebrow">RESUME INTELLIGENCE</span>
        <h2>Let's understand your experience.</h2>
        <p>
          Upload your resume and discover the skills, experience,
          and strengths that make you stand out.
        </p>
      </motion.div>

      <motion.section
        className={`upload-panel ${dragging ? "dragging" : ""}`}
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.15 }}
        onDragOver={(e) => {
          e.preventDefault();
          setDragging(true);
        }}
        onDragLeave={() => setDragging(false)}
        onDrop={(e) => {
          e.preventDefault();
          setDragging(false);
          handleFile(e.dataTransfer.files[0]);
        }}
      >
        <input
          id="resume-upload"
          type="file"
          accept=".pdf,.docx"
          hidden
          onChange={(e) => handleFile(e.target.files[0])}
        />

        <motion.div
          className="upload-icon"
          animate={{ y: dragging ? -6 : 0 }}
        >
          <FiUploadCloud size={30} />
        </motion.div>

        <h3>Drop your resume here</h3>
        <p>or choose a file from your computer</p>

        <label htmlFor="resume-upload" className="upload-button">
          Browse files
        </label>

        <span className="upload-hint">
          PDF or DOCX · Maximum file size 5 MB
        </span>

        <AnimatePresence>
          {file && (
            <motion.div
              className="selected-file"
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0 }}
            >
              <FiFileText size={22} />
              <div className="selected-file-info">
                <strong>{file.name}</strong>
                <span>{(file.size / 1024 / 1024).toFixed(2)} MB</span>
              </div>
              <button
                className="remove-file"
                onClick={() => {
                  setFile(null);
                  setResult(null);
                  setError("");
                }}
                aria-label="Remove selected file"
              >
                <FiX />
              </button>
            </motion.div>
          )}
        </AnimatePresence>

        <button
          className="analyze-button"
          disabled={!file || loading}
          onClick={analyzeResume}
        >
          {loading ? "Analyzing your resume..." : "Analyze my resume"}
        </button>

        {error && <p className="resume-error">{error}</p>}
      </motion.section>

      {result && (
        <motion.section
          className="analysis-result"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <div className="result-heading">
            <FiCheckCircle size={23} />
            <div>
              <h3>Resume analyzed successfully</h3>
              <p>Your extracted skills are ready to explore.</p>
            </div>
          </div>


<h4>
  Skills identified
  <span className="skill-count">{result.total_skills} skills found</span>
</h4>

<div className="skill-categories">
  {Object.entries(result.extracted_skills || {}).map(
    ([category, skills]) => (
      <div className="skill-category" key={category}>
        <h5>{category}</h5>
        <div className="skill-tags">
          {skills.map((skill) => (
            <span key={skill}>{skill}</span>
          ))}
        </div>
      </div>
    )
  )}
</div>

        </motion.section>
      )}

      <div className="privacy-note">
        <FiShield size={17} />
        <span>Your resume is handled securely within your workspace.</span>
      </div>
    </div>
  );
}

export default ResumeAnalyzer;
