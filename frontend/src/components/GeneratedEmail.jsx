import React from "react";
import "./GeneratedEmail.css";

const GeneratedEmail = ({ email, loading, error }) => {
  const copyToClipboard = () => {
    navigator.clipboard.writeText(email);
    alert("Email copied to clipboard!");
  };

  return (
    <div className="text-mail">
      {loading && (
        <p className="loading">
          <span className="spinner"></span> Generating email...
        </p>
      )}

      {!loading && !email && !error && (
        <p className="placeholder">
          Your generated email will appear here ✨
        </p>
      )}

      {email && !loading && (
        <>
          <textarea
            className="email-output"
            readOnly
            value={email}
          ></textarea>

          <button className="copy-btn" onClick={copyToClipboard}>
            Copy Email
          </button>
        </>
      )}

      {error && <p className="error">{error}</p>}
    </div>
  );
};

export default GeneratedEmail;
